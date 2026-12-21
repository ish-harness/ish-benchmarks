"""Shared live runner for the category benchmark."""

from __future__ import annotations

import sys

sys.modules.setdefault("run", sys.modules[__name__])
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))
sys.path.insert(0, str(BENCHMARKS.parent))
from trace_utils import save_attempt_trace, to_jsonable
from mean_stats import bootstrap_mean_ci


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
from langchain.tools import ToolRuntime
from langchain_core.messages import ToolMessage
from langgraph.types import Command

MODULE_ROOT = Path(__file__).resolve().parent
RESULTS = MODULE_ROOT / "results"

SKILL_DIR = MODULE_ROOT / "fixtures" / "skill_library"
ADJACENT_SKILLS = {
    "kafka-consumer-rebalance",
    "postgresql-pooler-session-mode",
    "jwt-id-token-validation",
}
SKILL_FACT_SOURCES = {
    "5000": "kafka-consumer-lag",
    "cooperativestickyassignor": "kafka-consumer-lag",
    "transaction": "postgresql-connection-pooling",
    "5 seconds": "postgresql-connection-pooling",
    "rs256": "jwt-token-hardening",
    "none": "jwt-token-hardening",
    "15 minutes": "jwt-token-hardening",
    "aud": "jwt-token-hardening",
    "iss": "jwt-token-hardening",
}
REQUIRED_SKILLS = set(SKILL_FACT_SOURCES.values())
ADDITIONAL_SKILLS = {
    path.name for path in SKILL_DIR.iterdir() if (path / "SKILL.md").is_file()
} - REQUIRED_SKILLS
SKILL_FACT_SOURCE_TERMS = {
    "5000": (
        "5,000",
        "5000",
        "5,000 messages",
        "5000 messages",
        "exceeding 5,000 messages",
        "exceeding 5000 messages",
    ),
    "cooperativestickyassignor": ("CooperativeStickyAssignor",),
    "transaction": ("transaction",),
    "5 seconds": (
        "5 seconds",
        "5s",
        "5 seconds maximum",
        "5s maximum",
        "maximum 5 seconds",
        "maximum 5s",
        "at most 5 seconds",
        "at most 5s",
    ),
    "rs256": ("RS256", "RS256 or EdDSA", "EdDSA"),
    "none": ("none",),
    "15 minutes": (
        "15 minutes",
        "15 minutes maximum",
        "maximum 15 minutes",
        "no more than 15 minutes",
        "not exceed 15 minutes",
        "up to 15 minutes",
    ),
    "aud": ("aud",),
    "iss": ("iss",),
}
SKILL_FACT_OUTPUT_FIELDS = {
    "5000": "kafka_lag_alert_threshold",
    "cooperativestickyassignor": "kafka_rebalance_assignor",
    "transaction": "pgbouncer_pool_mode",
    "5 seconds": "oltp_query_timeout",
    "rs256": "jwt_signing_algorithm",
    "none": "jwt_reject_none_algorithm",
    "15 minutes": "jwt_access_token_lifetime",
    "aud": "validate_audience_claim",
    "iss": "validate_issuer_claim",
}
SKILL_FACT_EXPECTED_VALUES = {
    "5000": 5000,
    "cooperativestickyassignor": "CooperativeStickyAssignor",
    "transaction": "transaction",
    "5 seconds": "5 seconds",
    "rs256": "RS256",
    "none": True,
    "15 minutes": "15 minutes",
    "aud": True,
    "iss": True,
}
REASONING_EFFORT = "medium"
MAX_OUTPUT_TOKENS = 1024
MAX_MODEL_CALLS = 8
SCHEDULE_SEED = 31415926
TOOL_NAME = "lookup_weather"
TOOL_DESCRIPTION = "Return the live weather observation for a city."
TOOL_CITY = "Oslo"
TOOL_RESULT = "Oslo: 7 C"


def model_request_kwargs(model_name: str) -> dict[str, Any]:
    """Return the shared model-family options using ISH's model capability policy.

    The ISH model capability policy determines which parameters the model adapter
    emits. Python framework adapters consume the same decisions here.
    """
    return {"reasoning_effort": REASONING_EFFORT}


def model_temperature_kwargs(model_name: str) -> dict[str, Any]:
    return {}


def effective_model_settings(model_name: str) -> dict[str, Any]:
    return {
        "temperature": None,
        "reasoning_effort": REASONING_EFFORT,
    }


WORKLOADS = {
    "progressive_skills": {
        "prompt": (
            "Resolve this production incident using the relevant skills in your catalog. "
            "Return JSON only, with a `facts` object containing these nine keys: "
            "kafka_lag_alert_threshold, kafka_rebalance_assignor, pgbouncer_pool_mode, "
            "oltp_query_timeout, jwt_signing_algorithm, jwt_reject_none_algorithm, "
            "jwt_access_token_lifetime, validate_audience_claim, and validate_issuer_claim. "
            "For every key, return an object with `value`, `source`, and `evidence`: the exact "
            "skill directory name that supports the value and a verbatim sentence or clause "
            "copied from that skill's SKILL.md. Include no extra fact keys."
        ),
        "required": [],
        "system": (
            "You are an SRE. Use the available skills to answer precisely. "
            "Do not infer controls that are not in the skill files. Every fact must cite its "
            "supporting skill directory and include an exact source quotation. Return valid JSON only."
        ),
    },
}

MODULE_CATEGORY = "source_grounded_skills"
MODULE_WORKLOADS = ["progressive_skills"]
WORKLOADS = {key: WORKLOADS[key] for key in MODULE_WORKLOADS}

TOOL_FIXTURES = {}

TOOL_FIXTURES = {
    key: value for key, value in TOOL_FIXTURES.items() if key in MODULE_WORKLOADS
}


def load_config() -> tuple[str, str, str]:
    values: dict[str, str | None] = {}
    for path in (MODULE_ROOT / ".env",):
        if path.exists():
            values.update(dotenv_values(path))
    endpoint = (
        values.get("AZURE_AI_ENDPOINT")
        or os.getenv("AZURE_AI_ENDPOINT")
        or os.getenv("OPENAI_BASE_URL")
    )
    key = (
        values.get("AZURE_AI_KEY")
        or os.getenv("AZURE_AI_KEY")
        or os.getenv("OPENAI_API_KEY")
    )
    model = (
        values.get("AZURE_AI_MODEL")
        or os.getenv("AZURE_AI_MODEL")
        or os.getenv("OPENAI_MODEL_NAME")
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
    calls_by_turn: dict[int, int] = {}

    async def measured(request: Any, stream: bool = False):
        turn = int(getattr(usage, "current_turn", 1))
        calls_by_turn[turn] = calls_by_turn.get(turn, 0) + 1
        if calls_by_turn[turn] > MAX_MODEL_CALLS:
            raise RuntimeError(f"Agent turn exceeded {MAX_MODEL_CALLS} model calls")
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


# Facts that a skill states as an upper limit. The prompt does not say how to phrase a value, so a value that states
# the limit with any upper-limit wording (including the skill's own "must not exceed 15 minutes") is correct.
# Wordings that change the meaning ("more than 15 minutes", "under 15 minutes") are not accepted.
_LIMIT_VALUES = {
    "5 seconds": ("5 seconds", "5 second", "5 secs", "5 sec", "5s", "five seconds"),
    "15 minutes": ("15 minutes", "15 minute", "15 mins", "15 min", "15m", "fifteen minutes"),
}
_LIMIT_PREFIXES = (
    "max", "maximum", "maximum of", "a maximum of", "at most", "no more than", "not more than", "up to",
    "not exceed", "not exceeding", "not to exceed", "must not exceed", "should not exceed", "does not exceed",
    "shall not exceed", "never exceed", "never exceeding", "less than or equal to", "limit", "limited to",
    "capped at", "cap",
)
_LIMIT_SUFFIXES = ("max", "maximum", "at most", "or less", "or fewer", "limit")


def _accepted_values(fact: str) -> set[str]:
    accepted = {normalize(term) for term in SKILL_FACT_SOURCE_TERMS[fact]}
    for core in _LIMIT_VALUES.get(fact, ()):
        accepted.add(normalize(core))
        accepted.update(normalize(f"{prefix} {core}") for prefix in _LIMIT_PREFIXES)
        accepted.update(normalize(f"{core} {suffix}") for suffix in _LIMIT_SUFFIXES)
    return accepted


def grade_skill_fact_citations(
    answer: str, read_sources: list[str] | None
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Require each expected value to cite a read skill with a verifiable quote."""
    failures: list[str] = []
    checks: dict[str, dict[str, Any]] = {}
    try:
        payload = json.loads(answer)
    except (TypeError, json.JSONDecodeError) as exc:
        # Some model responses omit exactly the final root-object brace. Repair
        # only that end-of-object omission; malformed fields or other syntax
        # errors remain failures and are still reported to the grader.
        candidate = answer.rstrip() if isinstance(answer, str) else ""
        if (
            isinstance(exc, json.JSONDecodeError)
            and candidate.endswith("}")
            and candidate.count("{") == candidate.count("}") + 1
            and candidate.count("[") == candidate.count("]")
        ):
            try:
                payload = json.loads(candidate + "}")
            except json.JSONDecodeError:
                payload = {}
                failures.append(f"skills answer must be valid JSON: {exc}")
        else:
            payload = {}
            failures.append(f"skills answer must be valid JSON: {exc}")
    if not isinstance(payload, dict):
        payload = {}
        failures.append("skills answer must be a JSON object")
    if not isinstance(payload.get("facts"), dict):
        payload["facts"] = {}
        failures.append("skills answer must contain a JSON object named 'facts'")

    read = set(read_sources or [])
    facts = payload["facts"]
    expected_fields = set(SKILL_FACT_OUTPUT_FIELDS.values())
    extra_fields = sorted(set(facts) - expected_fields)
    if extra_fields:
        failures.append(f"unexpected uncited fact fields: {extra_fields}")
    for fact, source in SKILL_FACT_SOURCES.items():
        field = SKILL_FACT_OUTPUT_FIELDS[fact]
        claim = facts.get(field)
        if not isinstance(claim, dict):
            claim = {}

        value = claim.get("value")
        expected = SKILL_FACT_EXPECTED_VALUES[fact]
        if isinstance(expected, bool):
            value_correct = type(value) is bool and value is expected
        else:
            actual = normalize(str(value)) if value is not None else ""
            value_correct = actual in _accepted_values(fact)
        if not value_correct:
            failures.append(
                f"wrong or missing value for {field}: expected {expected!r}, got {value!r}"
            )

        claimed_source = claim.get("source")
        source_correct = claimed_source == source
        if not source_correct:
            failures.append(
                f"wrong source for {field}: expected {source!r}, got {claimed_source!r}"
            )

        quote = claim.get("evidence")
        quote_text = quote.strip() if isinstance(quote, str) else ""
        source_path = SKILL_DIR / source / "SKILL.md"
        source_body = normalize(source_path.read_text(encoding="utf-8"))
        normalized_quote = normalize(quote_text)
        # The prompt asks for "a verbatim sentence or clause"; a clause is at least two words. No unstated length rule.
        evidence_verifies = (
            len(normalized_quote.split()) >= 2 and normalized_quote in source_body
        )
        if not evidence_verifies:
            failures.append(
                f"evidence for {field} must be a verbatim sentence or clause (at least two words) from {source}/SKILL.md"
            )

        source_was_read = source in read
        if not source_was_read:
            failures.append(
                f"supporting skill {source}/SKILL.md was not read before citing {field}"
            )
        checks[field] = {
            "expected_value": expected,
            "observed_value": value,
            "source": source,
            "claimed_source": claimed_source,
            "value_correct": value_correct,
            "source_correct": source_correct,
            "evidence_verifies": evidence_verifies,
            "evidence_sha256": hashlib.sha256(quote_text.encode()).hexdigest()
            if quote_text
            else None,
            "source_was_read": source_was_read,
        }

    return checks, failures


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
        "multi_tool_workflow": [
            "lookup_order",
            "lookup_shipment",
            "lookup_resolution_policy",
        ],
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
    if workload == "independent_signal_fanout" and (
        len(tool_arguments) != 3
        or any(args != {"service": "payments"} for args in tool_arguments)
    ):
        missing.append(
            f"all three signal tools must query payments: observed {tool_arguments}"
        )
    if workload == "multi_tool_workflow":
        expected_args = [
            {"order_reference": "ORD-7314"},
            {"internal_order_id": "IN-88231"},
            {"status": "delayed"},
        ]
        if tool_arguments != expected_args:
            missing.append(
                f"dependent tool arguments in order: {expected_args}; observed: {tool_arguments}"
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
        _, citation_failures = grade_skill_fact_citations(text, skill_sources)
        missing.extend(citation_failures)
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
    required_checks += int(
        workload
        in {"tool_selection", "multi_tool_workflow", "independent_signal_fanout"}
    )
    required_checks += 2 * int(workload == "large_payload_delegation")
    required_checks += (
        4 * len(SKILL_FACT_SOURCES) + 2
        if workload == "progressive_skills"
        else 0
    )
    required_checks += 4 * int(workload == "stateful_policy_dialogue")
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
    interval = bootstrap_mean_ci(values, seed, samples)
    return [round(value, 3) for value in interval] if interval else None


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
        self.refund_state = {
            "status": "pending",
            "refund_count": 0,
            "early_or_invalid_attempts": 0,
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
        # History entries are typed dicts (ish) or objects (the other frameworks).
        message_calls = (
            message.get("tool_calls") if isinstance(message, dict) else getattr(message, "tool_calls", None)
        )
        for call in message_calls or []:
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


def skill_evidence_record(
    read_sources: list[str], answer: str
) -> dict[str, Any]:
    """Capture read telemetry, source hashes, and answer-to-source checks."""
    read = set(read_sources)
    answer_checks, _ = grade_skill_fact_citations(answer, read_sources)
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
            **answer_checks.get(SKILL_FACT_OUTPUT_FIELDS[fact], {}),
        }
    additional_hashes = {
        name: hashlib.sha256((SKILL_DIR / name / "SKILL.md").read_bytes()).hexdigest()
        for name in sorted(read & ADDITIONAL_SKILLS)
    }
    return {
        "facts": facts,
        "answer_fact_checks": answer_checks,
        "read_relevant_sources": sorted(read & set(SKILL_FACT_SOURCES.values())),
        "read_additional_sources": sorted(read & ADDITIONAL_SKILLS),
        "additional_source_sha256": additional_hashes,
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
        )
        skill_evidence = (
            skill_evidence_record(usage.skill_sources, answer)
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
            root=MODULE_ROOT, suite="source_grounded_skills", framework=framework,
            sample_id=workload,
            config={"model": model_name, "endpoint": endpoint,
                    "system": WORKLOADS[workload]["system"],
                    "prompt": WORKLOADS[workload].get("prompt"),
                    "reasoning_effort": REASONING_EFFORT, "temperature": None,
                    "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                    "skill_catalog": sorted(p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file())},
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
                "mean_correctness_checks": round(
                    statistics.mean(
                        [r.get("correctness", {}).get("score", 0) for r in observations]
                    ),
                    1,
                )
                if observations
                else 0,
                "required_correctness_checks": max(
                    [r.get("correctness", {}).get("required_checks", 0) for r in observations],
                    default=0,
                ),
                # Report means over every observation. Correctness controls
                # winner eligibility, not which measured runs remain visible.
                "mean_total_tokens": round(
                    statistics.mean([r["total_tokens"] for r in observations]), 1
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
                            and fact.get("value_correct")
                            and fact.get("source_correct")
                            and fact.get("evidence_verifies")
                            for fact in (
                                r.get("skill_evidence", {}).get("facts", {}).values()
                            )
                        )
                        for r in observations
                    )
                    / len(observations),
                    1,
                )
                candidate["additional_read_rate_pct"] = round(
                    100
                    * sum(
                        bool(r.get("skill_evidence", {}).get("read_additional_sources"))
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
        summary[workload] = {
            "frameworks": candidates,
            "winner": winner,
            "winner_scope": "all_included_frameworks",
            "winner_rule": winner_rule
            + " A winner must pass all runs and have a non-overlapping bootstrap 95% mean interval on the primary metric; overlapping intervals mean no clear winner.",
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
            "native_framework_agent_and_tool_apis": True,
            **(
                {
                    "skills_catalog_size": sum(
                        (path / "SKILL.md").is_file() for path in SKILL_DIR.iterdir()
                    ),
                    "skills_additional_names": sorted(ADDITIONAL_SKILLS),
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
                "skills_additional_contract": {
                    "catalog_size": sum(
                        (path / "SKILL.md").is_file() for path in SKILL_DIR.iterdir()
                    ),
                    "additional_skills": sorted(ADDITIONAL_SKILLS),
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
                    "relevant_tools": [
                        "lookup_weather",
                        "lookup_exchange_rate",
                        "lookup_forecast",
                    ],
                    "irrelevant_additional_tool": "lookup_shipping_zone",
                    "typed_fields": {
                        "lookup_weather.city": "string",
                        "lookup_exchange_rate.base_currency": {
                            "type": "string",
                            "enum": ["USD", "EUR"],
                        },
                        "lookup_exchange_rate.quote_currency": {
                            "type": "string",
                            "enum": ["NOK", "SEK"],
                        },
                        "lookup_forecast.days": "integer",
                        "lookup_forecast.include_alerts": "boolean",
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
    return (
        f"# {framework}\n\n"
        f"Benchmark: {MODULE_CATEGORY}\n\n"
        f"Repetitions: {repetitions}\n\n"
        "```json\n"
        f"{json.dumps(payload['summary'], indent=2, ensure_ascii=False)}\n"
        "```\n"
    )


def _comparison_report(payload: dict[str, Any]) -> str:
    lines = [
        "# Source-grounded skills results",
        "",
        f"Model: `{payload['model']}`; repetitions: {payload['repetitions']}",
        "",
        "Correctness requires the expected fact, source attribution, quoted evidence, and telemetry confirming the supporting skill was read. Adjacent skill reads are recorded separately and do not invalidate an otherwise supported answer. Token winner requires a non-overlapping bootstrap 95% mean interval.",
        "",
    ]
    for workload, summary in payload["summary"].items():
        frameworks = summary["frameworks"]
        rankings = {
            metric: {
                row["framework"]: rank
                for rank, row in enumerate(
                    sorted(
                        frameworks,
                        key=lambda item: (item.get(metric) or float("inf"), item["framework"]),
                    ),
                    1,
                )
            }
            for metric in ("mean_total_tokens", "mean_wall_ms", "mean_model_latency_ms")
        }
        lines.extend(
            [
                f"## {workload}",
                "",
                "| Framework | Full passes | Mean checks | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Source grounded | Adjacent reads |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in frameworks:
            token_ci = row["total_tokens_mean_bootstrap_95_ci"]
            wall_ci = row["wall_ms_mean_bootstrap_95_ci"]
            token_range = f"{token_ci[0]:.1f}–{token_ci[1]:.1f}"
            wall_range = f"{wall_ci[0]:.1f}–{wall_ci[1]:.1f}"
            lines.append(
                f"| {row['framework']} | {row['successful_runs']}/{row['runs']} | {row['mean_correctness_checks']:.1f}/{row['required_correctness_checks']} | {row['mean_total_tokens']:.1f} ({token_range}) | {rankings['mean_total_tokens'][row['framework']]} | {row['mean_wall_ms']:.1f} ({wall_range}) | {rankings['mean_wall_ms'][row['framework']]} | {row.get('mean_model_latency_ms', 0):.1f} | {rankings['mean_model_latency_ms'][row['framework']]} | {row.get('mean_framework_overhead_ms', 0):.1f} | {row.get('source_fact_grounding_rate_pct', 0):.1f}% | {row.get('additional_read_rate_pct', 0):.1f}% |"
            )
        lines.extend(
            [
                "",
                f"Token winner: **{summary.get('winner') or 'No clear winner'}**.",
                "",
            ]
        )
    return "\n".join(lines)


async def main() -> int:
    repetitions = 4
    frameworks = ["ish", "ish_blackboard", "langchain_react", "deepagents", "google_adk"]
    payload = await run(
        repetitions=repetitions,
        implementation="ish",
        selected_frameworks=frameworks,
        selected_workloads=MODULE_WORKLOADS,
    )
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
    (RESULTS / "COMPARISON.md").write_text(
        _comparison_report(payload), encoding="utf-8"
    )
    return (
        0
        if all(r.get("correctness", {}).get("passed") for r in payload["results"])
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
