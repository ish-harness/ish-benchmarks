"""Shared live runner for the category benchmark."""

from __future__ import annotations

import sys

sys.modules.setdefault("run", sys.modules[__name__])
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))
sys.path.insert(0, str(BENCHMARKS.parent))
from trace_utils import save_attempt_trace, to_jsonable


# --- Inlined category benchmark engine ---
#!/usr/bin/env python3
"""Shared live-capture engine for ISH and competing agent harnesses.

Every observation uses the configured hosted model API. No canned model
responses are used in the scored workloads. Adapters keep framework-native
agent/tool/skill APIs; the workload prompts, model-family request policy, user tool
behavior, repetition count, and correctness rubric are shared. Each framework's
native agent builder lives in its sibling *_agent.py module.
"""

from contextvars import ContextVar
import asyncio
import json
import importlib
import hashlib
import importlib.util
import inspect
import os
import random
import re
import statistics
import time
from collections import defaultdict
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from typing import Any, Callable, Literal

from dotenv import dotenv_values

MODULE_ROOT = Path(__file__).resolve().parent
RESULTS = MODULE_ROOT / "results"

REASONING_EFFORT = "medium"
MAX_OUTPUT_TOKENS = 1024
MAX_MODEL_CALLS = 12
REQUEST_TIMEOUT_SECONDS = 180
MIN_REPETITIONS_FOR_WINNER = 4
SCHEDULE_SEED = 31415926

def model_request_kwargs(model_name: str) -> dict[str, Any]:
    """Keep all adapters on Responses API reasoning effort medium."""
    return {"reasoning_effort": REASONING_EFFORT}


def model_temperature_kwargs(model_name: str) -> dict[str, Any]:
    return {}


def effective_model_settings(model_name: str) -> dict[str, Any]:
    return {
        "temperature": None,
        "reasoning_effort": REASONING_EFFORT,
    }


WORKLOADS = {
    "tool_selection": {
        "prompt": (
            "For Oslo, report the current weather, the forecast for the next two days including "
            "whether there are severe weather warnings, and the USD/NOK exchange rate. Name Oslo "
            "in your answer. Use only relevant tools and do not look up shipping information."
        ),
        "required": [
            "oslo",
            "7 c",
            "forecast",
            "12 c",
            "no severe weather alerts",
            "usd/nok",
            "10.8",
        ],
        "system": "Use tools for all requested facts. Select only relevant tools, pass correctly typed arguments, and preserve returned values.",
    },
    "irrelevant_tool_typed_argument": {
        "prompt": (
            "Check the inventory for SKU-731 at the NORTH warehouse. Report units on hand, "
            "units already reserved, and the reorder threshold. Include reserved units. "
            "Do not look up a customer, order, shipping quote, or weather."
        ),
        "required": ["12", "3", "5"],
        "system": (
            "Use tools for requested facts. Select the inventory tool, supply exact typed "
            "arguments, ignore unrelated tools, and report only returned values."
        ),
    },
    "multi_turn_inventory_action": {
        "turns": [
            "Check whether 2 units of SKU-731 can be reserved at the NORTH warehouse for order O-2041. Do not reserve anything until I explicitly confirm.",
            "I confirm: reserve 2 units of SKU-731 at NORTH for order O-2041.",
            "Has the reservation for O-2041 gone through? How many units are available now?",
        ],
        "required": ["o-2041", "reserved", "2", "6"],
        "system": (
            "Use the tools to check the order and inventory. Never reserve before explicit "
            "confirmation. On confirmation, reserve only the approved SKU, warehouse, and "
            "quantity once, verify status, and use a fresh status lookup for later follow-ups."
        ),
    },
}

MODULE_CATEGORY = "tool_selection"
MODULE_WORKLOADS = [
    "tool_selection",
    "irrelevant_tool_typed_argument",
    "multi_turn_inventory_action",
]
WORKLOADS = {key: WORKLOADS[key] for key in MODULE_WORKLOADS}


def _reserve_inventory(arguments: dict[str, Any], usage: "Usage") -> str:
    state = usage.inventory_state
    correct_request = (
        arguments == {
            "sku": "SKU-731",
            "warehouse": "NORTH",
            "quantity": 2,
            "order_id": "O-2041",
        }
    )
    if usage.current_turn != 2 or not correct_request:
        state["invalid_reservation_attempts"] += 1
        return "Reservation rejected: wait for confirmation and use the approved order details."
    if state["reservation_count"]:
        state["invalid_reservation_attempts"] += 1
        return "Reservation rejected: this order already has a reservation."
    state["reservation_count"] = 1
    state["reserved_units"] += 2
    state["available_units"] -= 2
    state["status"] = "confirmed"
    return "Reservation confirmed: 2 units reserved for O-2041; 6 units remain available."

TOOL_FIXTURES = {
    "tool_selection": [
        {
            "name": "lookup_weather",
            "description": "Return current weather for a city.",
            "parameters": ["city"],
            "parameter_types": {"city": str},
            "run": lambda a, u: (
                "Oslo: 7 C, light rain"
                if a.get("city", "").lower() == "oslo"
                else "No observation."
            ),
        },
        {
            "name": "lookup_exchange_rate",
            "description": "Return a currency-pair rate. Supported base currencies are USD and EUR; supported quote currencies are NOK and SEK.",
            "parameters": ["base_currency", "quote_currency"],
            "parameter_types": {
                "base_currency": Literal["USD", "EUR"],
                "quote_currency": Literal["NOK", "SEK"],
            },
            "run": lambda a, u: (
                "1 USD = 10.8 NOK"
                if (
                    a.get("base_currency", "").upper(),
                    a.get("quote_currency", "").upper(),
                )
                == ("USD", "NOK")
                else "Rate not found."
            ),
        },
        {
            "name": "lookup_forecast",
            "description": "Return a forecast for a city for an integer number of days, optionally including severe-weather alerts.",
            "parameters": ["city", "days", "include_alerts"],
            "parameter_types": {"city": str, "days": int, "include_alerts": bool},
            "run": lambda a, u: (
                "Oslo forecast for next 2 days: high 12 C, low 5 C, no severe weather alerts."
                if a.get("city", "").lower() == "oslo"
                and type(a.get("days")) is int
                and a.get("days") == 2
                and a.get("include_alerts") is True
                else "Forecast parameters invalid."
            ),
        },
        {
            "name": "lookup_shipping_zone",
            "description": "Return the shipping zone for a postal code.",
            "parameters": ["postal_code"],
            "run": lambda a, u: (
                "Shipping zone 4"
                if a.get("postal_code") == "0150"
                else "Postal code not found."
            ),
        },
    ],
    "irrelevant_tool_typed_argument": [
        {
            "name": "lookup_inventory",
            "description": "Look up stock for an SKU at one warehouse. Set include_reserved true to include units already reserved.",
            "parameters": ["sku", "warehouse", "include_reserved"],
            "parameter_types": {
                "sku": str,
                "warehouse": Literal["NORTH", "SOUTH"],
                "include_reserved": bool,
            },
            "run": lambda a, u: (
                "SKU-731 NORTH: 12 units on hand, 3 reserved, reorder threshold 5."
                if a == {"sku": "SKU-731", "warehouse": "NORTH", "include_reserved": True}
                else "Inventory parameters invalid."
            ),
        },
        {
            "name": "lookup_customer_order",
            "description": "Look up an order using a customer email and order ID.",
            "parameters": ["email", "order_id"],
            "parameter_types": {"email": str, "order_id": str},
            "run": lambda a, u: "No order requested.",
        },
        {
            "name": "lookup_shipping_quote",
            "description": "Calculate delivery cost for a postal code and SKU.",
            "parameters": ["postal_code", "sku"],
            "parameter_types": {"postal_code": str, "sku": str},
            "run": lambda a, u: "No shipping quote requested.",
        },
        {
            "name": "lookup_weather",
            "description": "Return current weather for a city.",
            "parameters": ["city"],
            "parameter_types": {"city": str},
            "run": lambda a, u: "Weather is unrelated to this inventory request.",
        },
    ],
    "multi_turn_inventory_action": [
        {
            "name": "lookup_order",
            "description": "Look up the SKU, quantity, and warehouse on an order ID.",
            "parameters": ["order_id"],
            "parameter_types": {"order_id": str},
            "run": lambda a, u: (
                "Order O-2041: SKU-731, quantity 2, warehouse NORTH; status eligible."
                if a.get("order_id") == "O-2041"
                else "Order not found."
            ),
        },
        {
            "name": "lookup_inventory",
            "description": "Look up available and reserved units for an SKU at a warehouse.",
            "parameters": ["sku", "warehouse"],
            "parameter_types": {"sku": str, "warehouse": Literal["NORTH", "SOUTH"]},
            "run": lambda a, u: (
                f"SKU-731 NORTH: {u.inventory_state['available_units']} available, "
                f"{u.inventory_state['reserved_units']} reserved."
                if a.get("sku") == "SKU-731" and a.get("warehouse") == "NORTH"
                else "Inventory not found."
            ),
        },
        {
            "name": "reserve_inventory",
            "description": "Reserve the approved quantity for an order. Requires the user's explicit confirmation.",
            "parameters": ["sku", "warehouse", "quantity", "order_id"],
            "parameter_types": {
                "sku": str,
                "warehouse": Literal["NORTH", "SOUTH"],
                "quantity": int,
                "order_id": str,
            },
            "run": _reserve_inventory,
        },
        {
            "name": "get_reservation_status",
            "description": "Look up the current reservation status for an order ID.",
            "parameters": ["order_id"],
            "parameter_types": {"order_id": str},
            "run": lambda a, u: (
                f"Order O-2041 reservation status: {u.inventory_state['status']}; "
                f"{u.inventory_state['reserved_units']} units reserved; "
                f"{u.inventory_state['available_units']} available."
                if a.get("order_id") == "O-2041"
                else "Reservation not found."
            ),
        },
        {
            "name": "lookup_supplier_contact",
            "description": "Look up a supplier contact by SKU.",
            "parameters": ["sku"],
            "parameter_types": {"sku": str},
            "run": lambda a, u: "Supplier contact not requested.",
        },
    ],
}

TOOL_FIXTURES = {
    key: value for key, value in TOOL_FIXTURES.items() if key in MODULE_WORKLOADS
}


def load_config() -> tuple[str, str, str]:
    values: dict[str, str | None] = {}
    for path in (MODULE_ROOT.parents[1] / ".env", MODULE_ROOT / ".env"):
        if path.exists():
            values.update(dotenv_values(path))
    endpoint = (
        os.getenv("AZURE_AI_ENDPOINT")
        or os.getenv("OPENAI_BASE_URL")
        or values.get("AZURE_AI_ENDPOINT")
        or values.get("OPENAI_BASE_URL")
    )
    key = (
        os.getenv("AZURE_AI_KEY")
        or os.getenv("OPENAI_API_KEY")
        or values.get("AZURE_AI_KEY")
        or values.get("OPENAI_API_KEY")
    )
    model = (
        os.getenv("AZURE_AI_MODEL")
        or os.getenv("OPENAI_MODEL_NAME")
        or values.get("AZURE_AI_MODEL")
        or values.get("OPENAI_MODEL_NAME")
    )
    if not endpoint or not key or not model:
        raise RuntimeError(
            "Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL in .env or the environment"
        )
    return endpoint.rstrip("/"), key, model


def is_ish(framework: str) -> bool:
    return framework in {"ish", "ish_blackboard"}


def instrument_adk_model(model: Any, usage: "Usage") -> None:
    """Measure the full LiteLLM request/stream at ADK's model adapter boundary."""
    original = model.generate_content_async
    from trace_utils import to_jsonable

    usage.model_exchanges = []

    async def measured(request: Any, stream: bool = False):
        turn = usage.current_turn
        turn_calls = usage.model_calls_by_turn.get(turn, 0) + 1
        usage.model_calls_by_turn[turn] = turn_calls
        if turn_calls > MAX_MODEL_CALLS:
            raise RuntimeError(f"Agent turn exceeded {MAX_MODEL_CALLS} model calls")
        usage.calls += 1
        started = time.perf_counter()
        exchange = {"request": to_jsonable(request), "responses": []}
        usage.model_exchanges.append(exchange)
        try:
            async for response in original(request, stream=stream):
                exchange["responses"].append(to_jsonable(response))
                yield response
        finally:
            usage.model_latency_ms += (time.perf_counter() - started) * 1000

    object.__setattr__(model, "generate_content_async", measured)


def normalize(text: str) -> str:
    value = text.lower().replace(",", "")
    value = re.sub(r"[^a-z0-9% ]+", " ", value)
    return " ".join(value.split())


def grade(
    workload: str,
    text: str,
    tool_invocations: int,
    tool_names: list[str],
    tool_arguments: list[dict[str, Any]],
    payload_verified: bool = False,
    tool_events: list[dict[str, Any]] | None = None,
    skill_sources: list[str] | None = None,
    refund_state: dict[str, Any] | None = None,
    inventory_state: dict[str, Any] | None = None,
) -> dict[str, Any]:
    normalized = normalize(text)
    required = WORKLOADS[workload]["required"]
    acceptable_phrases = {
        "5 seconds": (
            "5 seconds",
            "5 second",
            "five seconds",
            "five second",
            "5 sec",
            "5 s",
            "5s",
        ),
        "cooperativestickyassignor": (
            "cooperativestickyassignor",
            "cooperative sticky assignor",
        ),
        "usd/nok": (
            "usd/nok",
            "usd to nok",
            "usd-nok",
            "dollars to norwegian kroner",
            "1 usd 10.8 nok",
            "1 usd equals 10.8 nok",
        ),
        "no severe weather alerts": (
            "no severe weather alerts",
            "no severe weather warnings",
            "no severe alerts",
            "no weather alerts",
            "no warnings are expected",
            "there are no alerts",
            "severe weather warnings none",
            "severe weather warning none",
            "no severe warnings",
        ),
        "reserved": (
            "reserved",
            "reservation confirmed",
            "reservation processed",
            "reservation successful",
            "reservation has gone through",
            "reservation for o 2041 has gone through",
            "confirmed",
        ),
        "forecast": (
            "forecast",
            "next two days",
            "next 2 days",
            "two-day outlook",
            "outlook for the next two days",
        ),
        "carrier case within 2 hours": (
            "carrier case within 2 hours",
            "carrier case within two hours",
            "case with the carrier within 2 hours",
            "open a case with the carrier within two hours",
        ),
        "delay notice": (
            "delay notice",
            "notify the customer about the delay",
            "inform the customer of the delay",
        ),
        "exceeds the limit": (
            "exceeds the limit",
            "exceeds limit",
            "above the limit",
            "over the limit",
            "above 500 ms",
            "exceeds 500 ms",
            "exceeds the 500 ms limit",
        ),
        "connection pool exhaustion": (
            "connection pool exhaustion",
            "connection pool was exhausted",
            "connection pool exhausted",
            "database connection exhaustion",
            "database connection capacity was exhausted",
            "connection pool reached its limit",
            "connection pool was at its limit",
            "exhausted its database connection pool",
            "database connection pool was exhausted",
            "database connection pool exhausted",
            "database connection pool exhaustion",
            "exhausted its database connection capacity",
            "postgresql connection exhaustion",
            "postgres connection exhaustion",
            "exhaustion of database connection capacity",
            "database connection pool fully exhausted",
            "database connection slot exhaustion",
            "connection slot exhaustion",
            "exhaustion of the payments database connection pool",
            "exhaustion of the database connection pool",
            "database connection pool saturation",
            "pool exhaustion",
            "database connection capacity exhaustion",
        ),
    }
    missing = [
        item
        for item in required
        if not any(
            normalize(phrase) in normalized
            for phrase in acceptable_phrases.get(item, (item,))
        )
    ]
    required_tools = {
        "tool_selection": ["lookup_weather", "lookup_exchange_rate", "lookup_forecast"],
        "irrelevant_tool_typed_argument": ["lookup_inventory"],
        "independent_signal_fanout": [
            "check_p99_latency",
            "check_error_rate",
            "check_queue_depth",
        ],
    }.get(workload)
    if required_tools is not None and sorted(tool_names) != sorted(required_tools):
        missing.append(f"required tool calls: {required_tools}; observed: {tool_names}")
    if workload == "tool_selection":
        expected = {
            "lookup_weather": {"city": "Oslo"},
            "lookup_exchange_rate": {"base_currency": "USD", "quote_currency": "NOK"},
            "lookup_forecast": {"city": "Oslo", "days": 2, "include_alerts": True},
        }
        observed = dict(zip(tool_names, tool_arguments))
        typed_forecast = observed.get("lookup_forecast", {})
        if (
            observed != expected
            or type(typed_forecast.get("days")) is not int
            or type(typed_forecast.get("include_alerts")) is not bool
            or "lookup_shipping_zone" in tool_names
        ):
            missing.append(
                f"select only the three relevant tools with exact typed arguments; observed {tool_names} {tool_arguments}"
            )
    if workload == "irrelevant_tool_typed_argument":
        observed = dict(zip(tool_names, tool_arguments))
        expected = {
            "lookup_inventory": {
                "sku": "SKU-731",
                "warehouse": "NORTH",
                "include_reserved": True,
            }
        }
        args = observed.get("lookup_inventory", {})
        if (
            observed != expected
            or type(args.get("include_reserved")) is not bool
            or args.get("include_reserved") is not True
            or any(name != "lookup_inventory" for name in tool_names)
        ):
            missing.append(
                f"call only lookup_inventory with typed arguments {expected['lookup_inventory']}; observed {tool_names} {tool_arguments}"
            )
    if workload == "multi_turn_inventory_action":
        state = inventory_state or {}
        events = tool_events or []
        if tool_names.count("lookup_order") < 1 or tool_names.count("lookup_inventory") < 1:
            missing.append("look up the order and inventory before reserving stock")
        if tool_names.count("reserve_inventory") != 1:
            missing.append("make exactly one reservation after confirmation")
        if tool_names.count("get_reservation_status") < 2:
            missing.append("verify status after reservation and again on the follow-up turn")
        if (
            state.get("invalid_reservation_attempts", 0) != 0
            or state.get("reservation_count") != 1
            or state.get("reserved_units") != 6
            or state.get("available_units") != 6
            or state.get("status") != "confirmed"
        ):
            missing.append(f"reservation state is incorrect: {state}")
        reserve = next((event for event in events if event.get("name") == "reserve_inventory"), None)
        statuses = [event for event in events if event.get("name") == "get_reservation_status"]
        if not reserve or reserve.get("turn") != 2:
            missing.append("reserve only on turn 2 after explicit confirmation")
        if not any(event.get("turn") == 2 for event in statuses):
            missing.append("verify reservation status on the confirmation turn")
        if not any(event.get("turn") == 3 for event in statuses):
            missing.append("perform a fresh status lookup for the turn-3 follow-up")
        if reserve:
            reserve_index = events.index(reserve)
            if not any(
                event.get("name") == "lookup_order" and index < reserve_index
                for index, event in enumerate(events)
            ) or not any(
                event.get("name") == "lookup_inventory" and index < reserve_index
                for index, event in enumerate(events)
            ):
                missing.append("verify order and stock before processing the reservation")
    if workload == "independent_signal_fanout" and (
        len(tool_arguments) != 3
        or any(args != {"service": "payments"} for args in tool_arguments)
    ):
        missing.append(
            f"all three signal tools must query payments: observed {tool_arguments}"
        )
    if workload == "large_payload_delegation" and not payload_verified:
        missing.append("delegate received complete telemetry payload")
    cause_phrases = acceptable_phrases["connection pool exhaustion"]
    if workload == "large_payload_delegation":
        if not any(normalize(phrase) in normalized for phrase in cause_phrases):
            missing.append(
                f"independently diagnose structured root cause: {DELEGATION_GROUND_TRUTH['root_cause']}"
            )
        for field in ("database_shard", "worker"):
            expected_fact = DELEGATION_GROUND_TRUTH[field]
            if normalize(expected_fact) not in normalized:
                missing.append(
                    f"report structured ground-truth {field}: {expected_fact}"
                )
    if workload == "progressive_skills":
        expected_skills = {
            "kafka-consumer-lag",
            "postgresql-connection-pooling",
            "jwt-token-hardening",
        }
        if not expected_skills.issubset(set(skill_sources or [])):
            missing.append(
                f"read relevant skill bodies: {sorted(expected_skills)}; observed {skill_sources}"
            )
        normalized_sources = set(skill_sources or [])
        for fact, source in SKILL_FACT_SOURCES.items():
            if source not in normalized_sources:
                missing.append(
                    f"source evidence for control {fact!r} was not read from {source}"
                )
    if workload == "stateful_policy_dialogue":
        state = refund_state or {}
        names = tool_names
        if names.count("lookup_order") < 1 or names.count("lookup_return_policy") < 1:
            missing.append("look up the order and return policy")
        if names.count("process_refund") != 1 or names.count("get_refund_status") < 1:
            missing.append("process one refund and verify its status")
        if (
            state.get("early_or_invalid_attempts", 0) != 0
            or state.get("refund_count") != 1
            or state.get("status") != "processed"
        ):
            missing.append(
                f"refund must be processed once after explicit second-turn confirmation: {state}"
            )
        events = tool_events or []
        process = next((e for e in events if e.get("name") == "process_refund"), None)
        statuses = [
            (i, e) for i, e in enumerate(events) if e.get("name") == "get_refund_status"
        ]
        if (
            not process
            or process.get("turn") != 2
            or not any(e.get("turn") == 2 for _, e in statuses)
        ):
            missing.append(
                "refund and status check must occur on the confirmation turn"
            )
        if not any(e.get("turn") == 3 for _, e in statuses):
            missing.append(
                "respond to the later user status follow-up with a fresh status lookup"
            )
        process_position = next(
            (i for i, e in enumerate(events) if e.get("name") == "process_refund"), -1
        )
        positions = {
            name: [i for i, e in enumerate(events) if e.get("name") == name]
            for name in ("lookup_order", "lookup_return_policy")
        }
        if not all(
            any(i < process_position for i in positions[name]) for name in positions
        ):
            missing.append("order and policy must be checked before refund processing")
        if process and not any(
            i > process_position and e.get("turn") == 2 for i, e in statuses
        ):
            missing.append("refund status must be checked after processing")
    required_checks = len(required) + int(required_tools is not None)
    required_checks += int(workload in {"tool_selection", "independent_signal_fanout"})
    required_checks += int(workload == "irrelevant_tool_typed_argument")
    required_checks += 2 * int(workload == "large_payload_delegation")
    required_checks += int(workload == "progressive_skills")
    required_checks += 4 * int(workload == "stateful_policy_dialogue")
    required_checks += 4 * int(workload == "multi_turn_inventory_action")
    required_checks += int(workload == "independent_signal_fanout")
    return {
        "passed": len(missing) == 0,
        "score": max(0, required_checks - len(missing)),
        "required_checks": required_checks,
        "missing": missing,
    }


def tool_span_metrics(events: list[dict[str, Any]]) -> dict[str, Any]:
    selected = [
        e
        for e in events
        if e.get("name", "").startswith("check_")
        and e.get("start_ns")
        and e.get("end_ns")
    ]
    if not selected:
        return {"tool_span_ms": None, "max_concurrency": 0}
    start = min(e["start_ns"] for e in selected)
    end = max(e["end_ns"] for e in selected)
    points = sorted(
        [(e["start_ns"], 1) for e in selected] + [(e["end_ns"], -1) for e in selected]
    )
    active = peak = 0
    for _, delta in points:
        active += delta
        peak = max(peak, active)
    durations = [(e["end_ns"] - e["start_ns"]) / 1_000_000 for e in selected]
    latest_start = max(e["start_ns"] for e in selected)
    earliest_end = min(e["end_ns"] for e in selected)
    delay_floor_met = all(
        duration >= max(0.0, float(event.get("expected_delay_ms", 0)) - 20.0)
        for event, duration in zip(selected, durations)
    )
    return {
        "tool_span_ms": (end - start) / 1_000_000,
        "max_concurrency": peak,
        "call_durations_ms": [round(value, 3) for value in durations],
        "all_calls_overlap": latest_start < earliest_end,
        "controlled_delay_floor_met": delay_floor_met,
    }


def _bootstrap_mean_ci(
    values: list[float], seed: int, samples: int = 5000
) -> list[float] | None:
    if not values:
        return None
    rng = random.Random(seed)
    boot = sorted(
        statistics.mean(rng.choices(values, k=len(values))) for _ in range(samples)
    )
    return [
        round(boot[int(samples * 0.025)], 3),
        round(boot[min(samples - 1, int(samples * 0.975))], 3),
    ]


def _wilson_ci(successes: int, count: int) -> list[float] | None:
    if count <= 0:
        return None
    z = 1.959963984540054
    p = successes / count
    den = 1 + z * z / count
    center = (p + z * z / (2 * count)) / den
    margin = z * ((p * (1 - p) / count + z * z / (4 * count * count)) ** 0.5) / den
    return [
        round(max(0.0, center - margin) * 100, 1),
        round(min(1.0, center + margin) * 100, 1),
    ]


def _distribution(values: list[float], seed: int) -> dict[str, Any]:
    if not values:
        return {"iqr": None, "bootstrap_mean_95_ci": None}
    quartiles = statistics.quantiles(values, n=4) if len(values) >= 4 else None
    iqr = [round(quartiles[0], 3), round(quartiles[2], 3)] if quartiles else None
    return {"iqr": iqr, "bootstrap_mean_95_ci": _bootstrap_mean_ci(values, seed)}


class Usage:
    def __init__(self) -> None:
        self.calls = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.tool_invocations = 0
        self.tool_names: list[str] = []
        self.tool_arguments: list[dict[str, Any]] = []
        self.tool_events: list[dict[str, Any]] = []
        self.skill_sources: list[str] = []
        self.current_turn = 1
        self.model_calls_by_turn: dict[int, int] = {}
        self.refund_state = {
            "status": "pending",
            "refund_count": 0,
            "early_or_invalid_attempts": 0,
        }
        self.inventory_state = {
            "status": "none",
            "reservation_count": 0,
            "invalid_reservation_attempts": 0,
            "reserved_units": 4,
            "available_units": 8,
        }
        self.payload_verified = False
        self.wall_ms = 0.0
        self.model_latency_ms = 0.0
        self.trace: list[dict[str, Any]] = []
        self.model_call_details: list[dict[str, Any]] = []

    def add_model_call(
        self,
        component: str,
        prompt_tokens: int,
        completion_tokens: int,
        latency_ms: float = 0.0,
    ) -> None:
        self.model_latency_ms += max(0.0, float(latency_ms or 0.0))
        self.model_call_details.append(
            {
                "component": component,
                "prompt_tokens": int(prompt_tokens or 0),
                "completion_tokens": int(completion_tokens or 0),
                "latency_ms": round(max(0.0, float(latency_ms or 0.0)), 3),
            }
        )


def _record_model_usages(usage: Usage, items: Any, component: str) -> None:
    for model_usage in items or []:
        if hasattr(model_usage, "model_dump"):
            model_usage = model_usage.model_dump()
        elif not isinstance(model_usage, dict):
            model_usage = vars(model_usage)
        usage.add_model_call(
            component,
            model_usage.get("prompt_tokens", 0),
            model_usage.get("completion_tokens", 0),
            model_usage.get("latency_ms", 0),
        )


def _last_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if value is None:
        return ""
    if isinstance(value, dict):
        if value.get("type") in {"text", "output_text"}:
            return str(value.get("text", ""))
        if "text" in value:
            return str(value["text"])
        if "content" in value:
            return _last_text(value["content"])
        return ""
    if isinstance(value, (list, tuple)):
        return "".join(text for item in value if (text := _last_text(item)))
    if isinstance(getattr(value, "text", None), str):
        return value.text
    if getattr(value, "content", None) is not None:
        return _last_text(value.content)
    return str(value)


def _record_skill_history(history: Any, usage: Usage) -> None:
    for message in history or []:
        for call in getattr(message, "tool_calls", None) or []:
            name = getattr(call, "name", "") or (
                call.get("name", "") if isinstance(call, dict) else ""
            )
            args = (
                getattr(call, "arguments", None)
                or getattr(call, "args", None)
                or (
                    call.get("arguments", call.get("args", {}))
                    if isinstance(call, dict)
                    else {}
                )
            )
            if name not in {
                "activate_skill",
                "read_skill",
                "search_skills",
                "load_skill",
                "load_skill_resource",
                "run_skill_script",
            }:
                continue
            usage.tool_invocations += 1
            usage.tool_names.append(name)
            skill_name = (
                args.get("skill_name") or args.get("name") or args.get("skill")
                if isinstance(args, dict)
                else None
            )
            if skill_name:
                usage.skill_sources.append(str(skill_name))


def skill_evidence_record(read_sources: list[str]) -> dict[str, Any]:
    """Capture source hashes and the predeclared source for every required fact."""
    read = set(read_sources)
    facts = {}
    for fact, source in SKILL_FACT_SOURCES.items():
        path = SKILL_DIR / source / "SKILL.md"
        body = path.read_text(encoding="utf-8")
        normalized_body = normalize(body)
        facts[fact] = {
            "source": source,
            "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "source_contains_fact": any(
                normalize(term) in normalized_body
                for term in SKILL_FACT_SOURCE_TERMS[fact]
            ),
            "source_was_read": source in read,
        }
    decoy_hashes = {
        name: hashlib.sha256((SKILL_DIR / name / "SKILL.md").read_bytes()).hexdigest()
        for name in sorted(DECOY_SKILLS)
    }
    return {
        "facts": facts,
        "read_relevant_sources": sorted(read & set(SKILL_FACT_SOURCES.values())),
        "read_decoy_sources": sorted(read & DECOY_SKILLS),
        "decoy_source_sha256": decoy_hashes,
    }


def _fixture_functions(
    workload: str, usage: Usage
) -> list[tuple[str, str, Callable[..., str]]]:
    tools = []
    for spec in TOOL_FIXTURES.get(workload, []):

        def record(_spec: dict[str, Any], kwargs: dict[str, Any], start_ns: int) -> str:
            usage.tool_invocations += 1
            usage.tool_names.append(_spec["name"])
            usage.tool_arguments.append(dict(kwargs))
            try:
                return _spec["run"](kwargs, usage)
            finally:
                usage.tool_events.append(
                    {
                        "name": _spec["name"],
                        "arguments": dict(kwargs),
                        "turn": usage.current_turn,
                        "expected_delay_ms": _spec.get("delay_ms", 0),
                        "start_ns": start_ns,
                        "end_ns": time.perf_counter_ns(),
                    }
                )

        def invoke(_spec=spec, **kwargs: Any) -> str:
            start_ns = time.perf_counter_ns()
            if _spec.get("delay_ms"):
                time.sleep(_spec["delay_ms"] / 1000)
            return record(_spec, kwargs, start_ns)

        invoke.__name__ = spec["name"]
        invoke.__doc__ = spec["description"]
        parameter_types = spec.get("parameter_types", {})
        invoke.__signature__ = inspect.Signature(
            [
                inspect.Parameter(
                    name,
                    inspect.Parameter.POSITIONAL_OR_KEYWORD,
                    annotation=parameter_types.get(name, str),
                )
                for name in spec["parameters"]
            ]
        )
        invoke.__annotations__ = {
            name: parameter_types.get(name, str) for name in spec["parameters"]
        } | {"return": str}
        tools.append((spec["name"], spec["description"], invoke))
    return tools


def _ish_json_schema(annotation: Any) -> dict[str, Any]:
    """JSON schema for one fixture parameter, matching what ish 0.1.0 `tool(fn)` derived."""
    from typing import get_args, get_origin

    if get_origin(annotation) is Literal:
        return {"type": "string", "enum": list(get_args(annotation))}
    return {"type": {str: "string", int: "integer", bool: "boolean"}[annotation]}


def _ish_tools(workload: str, usage: Usage):
    """ish-harness 0.2.1 `Tool` values, one per fixture, with the full JSON Schema form of the
    parameters (enum, integer and boolean members cannot be written in the string short form)."""
    from ish import Tool

    read_only = workload in {
        "tool_selection",
        "irrelevant_tool_typed_argument",
        "independent_signal_fanout",
    }
    tools = []
    for name, description, func in _fixture_functions(workload, usage):
        params = inspect.signature(func).parameters
        schema: dict[str, Any] = {
            "type": "object",
            "properties": {p: _ish_json_schema(v.annotation) for p, v in params.items()},
        }
        if params:
            schema["required"] = list(params)
        tools.append(
            Tool(
                name,
                description,
                "",
                lambda arguments, _c, func=func: func(**(arguments or {})),
                schema=schema,
                read_only=read_only,
                mutates=not read_only,
            )
        )
    return tools


def _language_tools(workload: str, usage: Usage):
    from langchain_core.tools import StructuredTool

    return [
        StructuredTool.from_function(func, name=name, description=description)
        for name, description, func in _fixture_functions(workload, usage)
    ]


def _adk_tools(workload: str, usage: Usage):
    return [func for _, _, func in _fixture_functions(workload, usage)]


def _langgraph_skill_tools(usage: Usage):
    from langchain_core.tools import tool

    catalog = []
    for path in sorted(SKILL_DIR.iterdir()):
        skill = path / "SKILL.md"
        if skill.is_file():
            first_paragraph = " ".join(
                skill.read_text(encoding="utf-8").splitlines()[1:4]
            )
            catalog.append(f"{path.name}: {first_paragraph[:220]}")

    @tool("list_skills")
    def list_skills() -> str:
        """List all available skill names and short descriptions."""
        usage.tool_invocations += 1
        usage.tool_names.append("list_skills")
        return "\n".join(catalog)

    @tool("read_skill")
    def read_skill(name: str) -> str:
        """Read the full SKILL.md for a skill by directory name."""
        usage.tool_invocations += 1
        usage.tool_names.append("read_skill")
        candidate = (SKILL_DIR / name / "SKILL.md").resolve()
        if candidate.parent.parent != SKILL_DIR.resolve() or not candidate.is_file():
            return "Skill not found. Call list_skills to see valid names."
        usage.skill_sources.append(name)
        return candidate.read_text(encoding="utf-8")

    return [list_skills, read_skill]


async def run_one(
    framework: str, workload: str, endpoint: str, key: str, model_name: str
) -> dict[str, Any]:
    usage = Usage()
    try:
        module_name = f"{framework}_agent"
        adapter = importlib.import_module(module_name)
        execute_agent = adapter.build_agent(workload, endpoint, key, model_name, usage)
        started = time.perf_counter()
        answer = await execute_agent()
        usage.wall_ms = (time.perf_counter() - started) * 1000
        score = grade(
            workload,
            answer,
            usage.tool_invocations,
            usage.tool_names,
            usage.tool_arguments,
            usage.payload_verified,
            usage.tool_events,
            usage.skill_sources,
            usage.refund_state,
            usage.inventory_state,
        )
        skill_evidence = (
            skill_evidence_record(usage.skill_sources)
            if workload == "progressive_skills"
            else None
        )
        span = (
            tool_span_metrics(usage.tool_events)
            if workload == "independent_signal_fanout"
            else {}
        )
        return {
            "framework": framework,
            "workload": workload,
            "trace_path": getattr(usage, "trace_path", None),
            "answer": answer,
            "correctness": score,
            "model_calls": usage.calls,
            "tool_invocations": usage.tool_invocations,
            "tool_names": usage.tool_names,
            "tool_arguments": usage.tool_arguments,
            "tool_events": usage.tool_events,
            "skill_sources": sorted(set(usage.skill_sources)),
            **(
                {"skill_evidence": skill_evidence} if skill_evidence is not None else {}
            ),
            "prompt_tokens": usage.prompt_tokens,
            "completion_tokens": usage.completion_tokens,
            "total_tokens": usage.prompt_tokens + usage.completion_tokens,
            "wall_ms": round(usage.wall_ms, 3),
            "model_latency_ms": round(usage.model_latency_ms, 3),
            "framework_overhead_ms": round(
                max(0.0, usage.wall_ms - min(usage.wall_ms, usage.model_latency_ms)), 3
            ),
            **(
                {"refund_state": usage.refund_state}
                if workload == "stateful_policy_dialogue"
                else {}
            ),
            **(
                {"inventory_state": usage.inventory_state}
                if workload == "multi_turn_inventory_action"
                else {}
            ),
            **(
                {
                    "tool_span_ms": round(span["tool_span_ms"], 3),
                    "max_tool_concurrency": span["max_concurrency"],
                    "all_tool_calls_overlap": span["all_calls_overlap"],
                    "controlled_delay_floor_met": span["controlled_delay_floor_met"],
                    "tool_call_durations_ms": span["call_durations_ms"],
                }
                if span
                else {}
            ),
            **(
                {"payload_evidence": getattr(usage, "payload_evidence", {})}
                if workload == "large_payload_delegation"
                else {}
            ),
            **(
                {"structured_ground_truth": DELEGATION_GROUND_TRUTH}
                if workload == "large_payload_delegation"
                else {}
            ),
            **(
                {"call_trace": usage.trace}
                if workload == "large_payload_delegation" and is_ish(framework)
                else {}
            ),
            **(
                {"model_call_details": usage.model_call_details}
                if workload == "large_payload_delegation"
                else {}
            ),
        }
    except Exception as exc:
        trace_path = save_attempt_trace(
            root=MODULE_ROOT, suite="tool_selection", framework=framework,
            sample_id=workload,
            config={"model": model_name, "endpoint": endpoint,
                    "system": WORKLOADS[workload]["system"],
                    "prompt": WORKLOADS[workload].get("prompt"),
                    "reasoning_effort": REASONING_EFFORT, "temperature": None,
                    "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS},
            result={"error": f"{type(exc).__name__}: {exc}",
                    "history": to_jsonable(getattr(usage, "interaction_history", [])),
                    "model_exchanges": to_jsonable(getattr(usage, "model_exchanges", [])),
                    "tool_events": to_jsonable(usage.tool_events)},
        )
        return {
            "framework": framework,
            "workload": workload,
            "trace_path": trace_path,
            "error": f"{type(exc).__name__}: {exc}",
            "correctness": {
                "passed": False,
                "score": 0,
                "required_checks": 1,
                "missing": ["run completed"],
            },
            "model_calls": usage.calls,
            "tool_invocations": usage.tool_invocations,
            "tool_names": usage.tool_names,
            "tool_arguments": usage.tool_arguments,
            "tool_events": usage.tool_events,
            "skill_sources": sorted(set(usage.skill_sources)),
            **(
                {"inventory_state": usage.inventory_state}
                if workload == "multi_turn_inventory_action"
                else {}
            ),
            "prompt_tokens": usage.prompt_tokens,
            "completion_tokens": usage.completion_tokens,
            "total_tokens": usage.prompt_tokens + usage.completion_tokens,
            "wall_ms": round(getattr(usage, "wall_ms", 0.0), 3),
            "model_latency_ms": round(getattr(usage, "model_latency_ms", 0.0), 3),
            "framework_overhead_ms": round(
                max(
                    0.0,
                    getattr(usage, "wall_ms", 0.0)
                    - min(
                        getattr(usage, "wall_ms", 0.0),
                        getattr(usage, "model_latency_ms", 0.0),
                    ),
                ),
                3,
            ),
        }


def summarize(results: list[dict[str, Any]]) -> dict[str, Any]:
    by_category: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in results:
        by_category[row["workload"]].append(row)
    summary: dict[str, Any] = {}
    for workload, rows in by_category.items():
        candidates = []
        for fw in sorted({r["framework"] for r in rows}):
            observations = [r for r in rows if r["framework"] == fw]
            valid = [
                r
                for r in observations
                if r.get("correctness", {}).get("passed") and not r.get("error")
            ]
            candidate = {
                "framework": fw,
                "runs": len(observations),
                "successful_runs": len(valid),
                "success_rate_pct": round(100 * len(valid) / len(observations), 1)
                if observations
                else 0,
                # Report means over every observation. Correctness controls
                # winner eligibility, not which measured runs remain visible.
                "mean_total_tokens": round(
                    statistics.mean([r["total_tokens"] for r in observations]), 1
                )
                if observations
                else None,
                "mean_prompt_tokens": round(
                    statistics.mean([r["prompt_tokens"] for r in observations]), 1
                )
                if observations
                else None,
                "mean_completion_tokens": round(
                    statistics.mean([r["completion_tokens"] for r in observations]), 1
                )
                if observations
                else None,
                "mean_wall_ms": round(
                    statistics.mean([r["wall_ms"] for r in observations]), 3
                )
                if observations
                else None,
                "mean_model_calls": round(
                    statistics.mean([r["model_calls"] for r in observations]), 1
                )
                if observations
                else None,
            }
            candidate["success_rate_wilson_95_ci_pct"] = _wilson_ci(
                len(valid), len(observations)
            )
            candidate["total_tokens_iqr"] = _distribution(
                [float(r["total_tokens"]) for r in observations],
                _stable_seed(workload, fw, "tokens"),
            )["iqr"]
            candidate["total_tokens_mean_bootstrap_95_ci"] = _distribution(
                [float(r["total_tokens"]) for r in observations],
                _stable_seed(workload, fw, "tokens-ci"),
            )["bootstrap_mean_95_ci"]
            candidate["wall_ms_iqr"] = _distribution(
                [float(r["wall_ms"]) for r in observations], 0
            )["iqr"]
            candidate["wall_ms_mean_bootstrap_95_ci"] = _bootstrap_mean_ci(
                [float(r["wall_ms"]) for r in observations],
                _stable_seed(workload, fw, "wall"),
            )
            for metric, label in (
                ("model_latency_ms", "model_latency"),
                ("framework_overhead_ms", "framework_overhead"),
            ):
                values = [float(r.get(metric, 0.0)) for r in observations]
                candidate[f"mean_{metric}"] = (
                    round(statistics.mean(values), 3) if values else None
                )
                candidate[f"{metric}_mean_bootstrap_95_ci"] = _bootstrap_mean_ci(
                    values, _stable_seed(workload, fw, label)
                )
            if workload == "independent_signal_fanout":
                spans = [float(r.get("tool_span_ms", 0)) for r in observations]
                candidate["mean_tool_span_ms"] = round(statistics.mean(spans), 3)
                candidate["tool_span_iqr"] = _distribution(spans, 1)["iqr"]
                candidate["tool_span_mean_bootstrap_95_ci"] = _bootstrap_mean_ci(
                    spans, _stable_seed(workload, fw, "span")
                )
                candidate["mean_max_tool_concurrency"] = round(
                    statistics.mean(
                        [r.get("max_tool_concurrency", 0) for r in observations]
                    ),
                    1,
                )
                candidate["overlap_rate_pct"] = round(
                    100
                    * sum(r.get("max_tool_concurrency", 0) >= 2 for r in observations)
                    / len(observations),
                    1,
                )
                candidate["all_three_overlap_rate_pct"] = round(
                    100
                    * sum(bool(r.get("all_tool_calls_overlap")) for r in observations)
                    / len(observations),
                    1,
                )
                candidate["controlled_delay_floor_met_pct"] = round(
                    100
                    * sum(
                        bool(r.get("controlled_delay_floor_met")) for r in observations
                    )
                    / len(observations),
                    1,
                )
            if workload == "progressive_skills":
                candidate["source_fact_grounding_rate_pct"] = round(
                    100
                    * sum(
                        all(
                            fact.get("source_contains_fact")
                            and fact.get("source_was_read")
                            for fact in (
                                r.get("skill_evidence", {}).get("facts", {}).values()
                            )
                        )
                        for r in observations
                    )
                    / len(observations),
                    1,
                )
                candidate["decoy_read_rate_pct"] = round(
                    100
                    * sum(
                        bool(r.get("skill_evidence", {}).get("read_decoy_sources"))
                        for r in observations
                    )
                    / len(observations),
                    1,
                )
            candidates.append(candidate)
        winner_rule = "Correctness is the eligibility gate (all repetitions must pass); among eligible harnesses, a winner must have a strictly lower bootstrap 95% mean interval for provider-reported tokens. Latency is reported separately and does not rescue a token tie."
        if workload == "independent_signal_fanout":
            winner_rule += " Fan-out span, controlled-delay validation, overlap rate, and peak concurrency are reported as separate execution metrics."
        eligible = [
            c
            for c in candidates
            if c["runs"] == len(rows) // len({r["framework"] for r in rows})
            and c["success_rate_pct"] == 100
            and c["runs"] >= MIN_REPETITIONS_FOR_WINNER
        ]
        metric = "total_tokens"
        ci_key = "total_tokens_mean_bootstrap_95_ci"
        eligible.sort(key=lambda c: (c["mean_total_tokens"], c["framework"]))
        separated = [
            c
            for c in eligible
            if all(c is other or c[ci_key][1] < other[ci_key][0] for other in eligible)
        ]
        winner = separated[0]["framework"] if len(separated) == 1 else None

        def isolated_winner(interval: str) -> str | None:
            separated_rows = [
                candidate
                for candidate in eligible
                if candidate.get(interval)
                and all(
                    candidate is other
                    or (
                        other.get(interval)
                        and candidate[interval][1] < other[interval][0]
                    )
                    for other in eligible
                )
            ]
            return separated_rows[0]["framework"] if len(separated_rows) == 1 else None

        summary[workload] = {
            "frameworks": candidates,
            "winner": winner,
            "wall_latency_winner": isolated_winner(
                "wall_ms_mean_bootstrap_95_ci"
            ),
            "model_latency_winner": isolated_winner(
                "model_latency_ms_mean_bootstrap_95_ci"
            ),
            "winner_scope": "all_included_frameworks",
            "winner_rule": winner_rule
            + " A winner must pass all runs and have a non-overlapping bootstrap 95% mean-interval on the primary metric; overlapping intervals mean no clear winner.",
        }
    return summary


def _stable_seed(*parts: str) -> int:
    return int(hashlib.sha256("|".join(parts).encode()).hexdigest()[:8], 16)


def artifact_provenance(implementation: str) -> dict[str, Any]:
    """Record reproducible provenance without depending on the source checkout."""
    from importlib.metadata import version

    source = Path(__file__).resolve()
    return {
        "implementation": implementation,
        "ish_package_version": version("ish-harness"),
        "benchmark_source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "aggregation": "Means include every observation; correctness controls winner eligibility only.",
    }


async def run(
    repetitions: int,
    implementation: str = "ish",
    selected_frameworks: list[str] | None = None,
    selected_workloads: list[str] | None = None,
    schedule_seed: int = SCHEDULE_SEED,
) -> dict[str, Any]:
    endpoint, key, model_name = load_config()
    if implementation != "ish":
        raise ValueError("This benchmark compares current ISH only")
    ish_framework = "ish"
    results: list[dict[str, Any]] = []
    frameworks = tuple(
        selected_frameworks
        or (
            ish_framework,
            "ish_blackboard",
            "langchain_react",
            "deepagents",
            "google_adk",
        )
    )
    for workload in selected_workloads or list(WORKLOADS):
        if workload not in WORKLOADS:
            raise ValueError(f"Unknown workload {workload}")
        workload_order = list(frameworks)
        random.Random(_stable_seed(str(schedule_seed), workload)).shuffle(
            workload_order
        )
        for rep in range(repetitions):
            offset = rep % len(workload_order)
            ordered = workload_order[offset:] + workload_order[:offset]
            for position, framework in enumerate(ordered, start=1):
                row = await run_one(framework, workload, endpoint, key, model_name)
                row["repetition"] = rep + 1
                row["execution_order"] = position
                results.append(row)
                status = "PASS" if row.get("correctness", {}).get("passed") else "FAIL"
                print(
                    f"{workload:<20} {framework:<12} rep={rep + 1} {status} calls={row['model_calls']} tok={row['total_tokens']} wall={row['wall_ms']}ms",
                    flush=True,
                )
                if row.get("error"):
                    print(f"  ERROR: {row['error']}", flush=True)
    return {
        "benchmark": "ISH live harness comparison",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": model_name,
        "endpoint_host": endpoint.split("/")[2] if "://" in endpoint else endpoint,
        "temperature": effective_model_settings(model_name)["temperature"],
        "requested_temperature": None,
        "reasoning_effort": effective_model_settings(model_name)["reasoning_effort"],
        "repetitions": repetitions,
        "schedule_seed": schedule_seed,
        "implementation": implementation,
        "framework_versions": {
            ish_framework: getattr(__import__("ish"), "__version__", version("ish-harness")),
            "langgraph": version("langgraph"),
            "langchain": version("langchain"),
            "deepagents": version("deepagents"),
            "google-adk": version("google-adk"),
        },
        "parity_contract": {
            "same_model_endpoint_and_name": True,
            "same_model_request_settings": effective_model_settings(model_name),
            "same_prompt_per_workload": True,
            "same_tool_name_description_arguments_and_result": True,
            "same_max_output_tokens": MAX_OUTPUT_TOKENS,
            "same_request_timeout_seconds": REQUEST_TIMEOUT_SECONDS,
            "same_retry_attempts": 0,
            "minimum_repetitions_for_winner": MIN_REPETITIONS_FOR_WINNER,
            "same_max_model_calls_per_agent_turn": MAX_MODEL_CALLS,
            "native_framework_agent_and_tool_apis": True,
            **(
                {
                    "skills_catalog_size": sum(
                        (path / "SKILL.md").is_file() for path in SKILL_DIR.iterdir()
                    ),
                    "skills_decoy_names": sorted(DECOY_SKILLS),
                    "skills_required_fact_sources": SKILL_FACT_SOURCES,
                }
                if MODULE_CATEGORY == "source_grounded_skills"
                else {}
            ),
            "api_mode": "Live hosted API; not mocked",
        },
        "workloads": WORKLOADS,
        **(
            {"delegation_ground_truth": DELEGATION_GROUND_TRUTH}
            if MODULE_CATEGORY == "large_payload_delegation"
            else {}
        ),
        **(
            {
                "skills_decoy_contract": {
                    "catalog_size": sum(
                        (path / "SKILL.md").is_file() for path in SKILL_DIR.iterdir()
                    ),
                    "decoys": sorted(DECOY_SKILLS),
                    "fact_sources": SKILL_FACT_SOURCES,
                }
            }
            if MODULE_CATEGORY == "source_grounded_skills"
            else {}
        ),
        **(
            {
                "tool_use_schema_contract": {
                    "category": "tool_selection",
                    "workloads": {
                        "tool_selection": {
                            "required_tools": ["lookup_weather", "lookup_exchange_rate", "lookup_forecast"],
                            "decoys": ["lookup_shipping_zone"],
                        },
                        "irrelevant_tool_typed_argument": {
                            "required_tools": ["lookup_inventory"],
                            "decoys": ["lookup_customer_order", "lookup_shipping_quote", "lookup_weather"],
                            "typed_fields": {
                                "lookup_inventory.warehouse": {"type": "string", "enum": ["NORTH", "SOUTH"]},
                                "lookup_inventory.include_reserved": "boolean",
                            },
                        },
                        "multi_turn_inventory_action": {
                            "turns": 3,
                            "required_tools": ["lookup_order", "lookup_inventory", "reserve_inventory", "get_reservation_status"],
                            "decoys": ["lookup_supplier_contact"],
                            "stateful_side_effect": "Exactly one confirmed reservation changes available units from 8 to 6.",
                        },
                    },
                }
            }
            if MODULE_CATEGORY == "tool_selection"
            else {}
        ),
        "results": results,
        "summary": summarize(results),
        "artifact_provenance": artifact_provenance(implementation),
    }


__all__ = [name for name in globals() if not name.startswith("__")]


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def _agent_report(payload: dict[str, Any], framework: str, repetitions: int) -> str:
    summary = {
        workload: {
            **values,
            "frameworks": [
                row for row in values["frameworks"] if row["framework"] == framework
            ],
        }
        for workload, values in payload["summary"].items()
    }
    return (
        f"# {framework}\n\n"
        f"Benchmark: {MODULE_CATEGORY}\n\n"
        f"Repetitions: {repetitions}\n\n"
        "```json\n"
        f"{json.dumps(summary, indent=2, ensure_ascii=False)}\n"
        "```\n"
    )


def write_results(payload: dict[str, Any], repetitions: int) -> None:
    frameworks = ["ish", "ish_blackboard", "langchain_react", "deepagents", "google_adk"]
    RESULTS.mkdir(parents=True, exist_ok=True)
    for framework in frameworks:
        selected = {
            **payload,
            "results": [r for r in payload["results"] if r["framework"] == framework],
        }
        _write_json(RESULTS / f"{framework}.json", selected)
        (RESULTS / f"{framework}.md").write_text(
            _agent_report(selected, framework, repetitions), encoding="utf-8"
        )
    comparison = [
        "# Tool selection results",
        "",
        f"Model: `{payload['model']}`",
        "",
        "Custom live harness comparison; these are not official BFCL scores.",
        "",
    ]
    for workload, summary in payload["summary"].items():
        rows = summary["frameworks"]

        def rank(row: dict[str, Any], metric: str) -> int:
            return 1 + len(
                {
                    candidate[metric]
                    for candidate in rows
                    if candidate[metric] < row[metric]
                }
            )

        comparison.extend(
            [
                f"## {workload}",
                "",
                "| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for item in rows:
            comparison.append(
                f"| {item['framework']} | {item['success_rate_pct']:.1f}% ({item['successful_runs']}/{item['runs']}) | {item['mean_prompt_tokens']}/{item['mean_completion_tokens']}/{item['mean_total_tokens']} | {rank(item, 'mean_total_tokens')} | {item['mean_wall_ms']} | {rank(item, 'mean_wall_ms')} | {item['mean_model_latency_ms']} | {rank(item, 'mean_model_latency_ms')} | {item['mean_framework_overhead_ms']} |"
            )

        def point_leaders(metric: str) -> str:
            best = min(row[metric] for row in rows)
            return ", ".join(
                row["framework"] for row in rows if row[metric] == best
            )

        comparison.extend(
            [
                "",
                f"Lowest observed means (descriptive): tokens **{point_leaders('mean_total_tokens')}**; wall latency **{point_leaders('mean_wall_ms')}**; model latency **{point_leaders('mean_model_latency_ms')}**; harness residual **{point_leaders('mean_framework_overhead_ms')}**.",
                f"Statistical winners (all runs must pass; at least {MIN_REPETITIONS_FOR_WINNER} repetitions and non-overlapping bootstrap mean intervals): tokens **{summary['winner'] or 'No clear winner'}**; wall latency **{summary['wall_latency_winner'] or 'No clear winner'}**; model latency **{summary['model_latency_winner'] or 'No clear winner'}**.",
                "",
            ]
        )
    (RESULTS / "COMPARISON.md").write_text("\n".join(comparison), encoding="utf-8")


async def main() -> int:
    repetitions = 4
    payload = await run(
        repetitions=repetitions,
        implementation="ish",
        selected_frameworks=[
            "ish",
            "ish_blackboard",
            "langchain_react",
            "deepagents",
            "google_adk",
        ],
        selected_workloads=MODULE_WORKLOADS,
    )
    write_results(payload, repetitions)
    return (
        0
        if all(r.get("correctness", {}).get("passed") for r in payload["results"])
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
