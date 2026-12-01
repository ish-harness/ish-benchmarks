"""Shared live runner for the native workflow-engine comparison."""

from __future__ import annotations
import asyncio, hashlib, importlib, json, os, random, statistics, time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from dotenv import dotenv_values
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from trace_utils import save_attempt_trace, to_jsonable, tool_contracts

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
REPETITIONS = 4
REASONING_EFFORT = "medium"
MAX_OUTPUT_TOKENS = 1024
MAX_MODEL_CALLS = 9
MAX_MODEL_CALLS_PER_STAGE = 3
SYSTEM = "Use the one tool available in each stage. Call it with the requested value, then report the result. Never invent tool results."
START_PROMPT = "Investigate delayed order ORD-7314. Retrieve the order, then its shipment using the returned internal order ID, then the resolution policy using the returned status. Report the internal order ID, status, carrier, latest scan, and required customer actions."
ORDER_PROMPT = (
    "Look up order ORD-7314. Report its internal order ID, status, and destination."
)
SHIPMENT_PROMPT = "Order lookup result: {order_result}\nUse the internal order ID from that result to look up the shipment. Report the carrier and latest scan."
POLICY_PROMPT = "Order lookup result: {order_result}\nShipment lookup result: {shipment_result}\nUse the order status to look up the approved resolution policy, then report all requested facts together."
FRAMEWORKS = {
    "ish": "ish_workflow",
    "ish_blackboard": "ish_blackboard_workflow",
    "langgraph": "langgraph_workflow",
    "google_adk": "google_adk_workflow",
}


@dataclass
class Usage:
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    model_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    model_latency_ms: float = 0.0

    def record_model(
        self, prompt: int = 0, completion: int = 0, latency_ms: float = 0.0
    ):
        self.model_calls += 1
        self.prompt_tokens += int(prompt or 0)
        self.completion_tokens += int(completion or 0)
        self.model_latency_ms += max(0, float(latency_ms or 0))


def config():
    values = dotenv_values(HERE / ".env")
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
        raise RuntimeError("Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL")
    return endpoint.rstrip("/"), key, model


def model_options(model):
    return {"reasoning_effort": REASONING_EFFORT}


def tool_fixtures(usage: Usage):
    def record(name, args, result):
        usage.tool_calls.append({"name": name, "arguments": args})
        return result

    def lookup_order(order_reference: str) -> str:
        if order_reference != "ORD-7314":
            return record(
                "lookup_order", {"order_reference": order_reference}, "Order not found."
            )
        return record(
            "lookup_order",
            {"order_reference": order_reference},
            "Order ORD-7314: internal order ID IN-88231; status delayed; destination Oslo.",
        )

    def lookup_shipment(internal_order_id: str) -> str:
        if internal_order_id != "IN-88231":
            return record(
                "lookup_shipment",
                {"internal_order_id": internal_order_id},
                "Shipment not found.",
            )
        return record(
            "lookup_shipment",
            {"internal_order_id": internal_order_id},
            "Shipment for IN-88231: carrier NordShip; latest scan customs hold.",
        )

    def lookup_resolution_policy(status: str) -> str:
        if status.lower() != "delayed":
            return record(
                "lookup_resolution_policy", {"status": status}, "No policy found."
            )
        return record(
            "lookup_resolution_policy",
            {"status": status},
            "For delayed orders, open a carrier case within 2 hours and send the customer a delay notice.",
        )

    for n, d, f in [
        ("lookup_order", "Retrieve an order by reference.", lookup_order),
        ("lookup_shipment", "Retrieve shipment by internal order ID.", lookup_shipment),
        (
            "lookup_resolution_policy",
            "Retrieve resolution policy by order status.",
            lookup_resolution_policy,
        ),
    ]:
        f.__name__ = n
        f.__doc__ = d
    return [lookup_order, lookup_shipment, lookup_resolution_policy]


def grade(answer, calls):
    expected = [
        {"name": "lookup_order", "arguments": {"order_reference": "ORD-7314"}},
        {"name": "lookup_shipment", "arguments": {"internal_order_id": "IN-88231"}},
        {"name": "lookup_resolution_policy", "arguments": {"status": "delayed"}},
    ]
    text = " ".join(str(answer).lower().replace("_", " ").split())
    required = (
        "in-88231",
        "delayed",
        "nordship",
        "customs hold",
        "carrier case within 2 hours",
        "delay notice",
    )
    missing = [f"missing answer fact: {x}" for x in required if x not in text]
    actual = [dict(call) for call in calls]
    for call in actual:
        if call.get("name") == "lookup_resolution_policy":
            arguments = dict(call.get("arguments", {}))
            if isinstance(arguments.get("status"), str):
                arguments["status"] = arguments["status"].lower()
            call["arguments"] = arguments
    if actual != expected:
        missing.append(f"tool trace mismatch: expected {expected}, got {calls}")
    return not missing, missing


async def run_once(framework, endpoint, key, model, repetition):
    usage = Usage()
    context = {
        "endpoint": endpoint,
        "key": key,
        "model_name": model,
        "model_options": model_options(model),
        "usage": usage,
        "system": SYSTEM,
        "start_prompt": START_PROMPT,
        "order_prompt": ORDER_PROMPT,
        "shipment_prompt": SHIPMENT_PROMPT,
        "policy_prompt": POLICY_PROMPT,
        "tools": tool_fixtures(usage),
    }
    module = importlib.import_module(FRAMEWORKS[framework])
    workflow = module.build_workflow(context)
    started = time.perf_counter()
    answer = await workflow()
    wall = (time.perf_counter() - started) * 1000
    correct, missing = grade(answer, usage.tool_calls)
    trace_path = save_attempt_trace(
        root=HERE, suite="workflow_engines", framework=framework,
        sample_id=f"rep-{repetition}",
        config={"model": model, "endpoint": endpoint, "reasoning_effort": REASONING_EFFORT,
                "temperature": None, "system": SYSTEM, "start_prompt": START_PROMPT,
                "order_prompt": ORDER_PROMPT, "shipment_prompt": SHIPMENT_PROMPT,
                "policy_prompt": POLICY_PROMPT, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "max_model_calls": MAX_MODEL_CALLS, "model_calls_per_stage": MAX_MODEL_CALLS_PER_STAGE,
                "tool_contracts": tool_contracts(context["tools"])},
        result={"answer": answer, "correct": correct, "missing": missing,
                "tool_calls": to_jsonable(usage.tool_calls),
                "model_exchanges": to_jsonable(getattr(usage, "model_exchanges", [])),
                "model_events": to_jsonable(getattr(usage, "model_events", [])),
                "model_histories": to_jsonable(getattr(usage, "model_histories", [])),
                "workflow_state": to_jsonable(getattr(usage, "workflow_state", {})),
                "model_usages": to_jsonable({"prompt_tokens": usage.prompt_tokens,
                                              "completion_tokens": usage.completion_tokens,
                                              "calls": usage.model_calls})},
    )
    return {
        "framework": framework,
        "repetition": repetition,
        "trace_path": trace_path,
        "answer": answer,
        "correct": correct,
        "missing": missing,
        "tool_calls": usage.tool_calls,
        "model_calls": usage.model_calls,
        "prompt_tokens": usage.prompt_tokens,
        "completion_tokens": usage.completion_tokens,
        "total_tokens": usage.prompt_tokens + usage.completion_tokens,
        "wall_ms": round(wall, 3),
        "model_latency_ms": round(usage.model_latency_ms, 3),
        "framework_overhead_ms": round(max(0, wall - usage.model_latency_ms), 3),
    }


def summary(rows):
    ok = [r for r in rows if "error" not in r]
    return {
        "runs": len(rows),
        "correct_runs": sum(bool(r.get("correct")) for r in rows),
        "correctness_pct": round(
            100 * sum(bool(r.get("correct")) for r in rows) / len(rows), 1
        )
        if rows
        else 0,
        "mean_total_tokens": statistics.mean([r["total_tokens"] for r in ok])
        if ok
        else None,
        "mean_wall_ms": round(statistics.mean([r["wall_ms"] for r in ok]), 3)
        if ok
        else None,
        "mean_model_latency_ms": round(
            statistics.mean([r["model_latency_ms"] for r in ok]), 3
        )
        if ok
        else None,
        "mean_framework_overhead_ms": round(
            statistics.mean([r["framework_overhead_ms"] for r in ok]), 3
        )
        if ok
        else None,
    }


def mean_bootstrap_ci(values, seed, draws=5000):
    if not values:
        return None
    if len(values) == 1:
        return values[0], values[0]
    rng = random.Random(seed)
    samples = sorted(
        statistics.mean(rng.choices(values, k=len(values))) for _ in range(draws)
    )
    return samples[int(draws * 0.025)], samples[min(draws - 1, int(draws * 0.975))]


def comparison_report(payloads):
    rows_by_framework = {payload["framework"]: payload["results"] for payload in payloads}
    metrics = {"tokens": "total_tokens", "wall": "wall_ms", "model": "model_latency_ms"}
    stats = {}
    for framework, rows in rows_by_framework.items():
        completed = [row for row in rows if "error" not in row]
        stats[framework] = {
            "correct": sum(bool(row.get("correct")) for row in rows),
            "runs": len(rows),
            "overhead": statistics.mean(
                [float(row.get("framework_overhead_ms", 0)) for row in completed]
            ) if completed else None,
        }
        for metric, field in metrics.items():
            values = [float(row.get(field, 0)) for row in completed]
            stats[framework][metric] = statistics.mean(values) if values else None
            seed = int(hashlib.sha256(f"workflow|{framework}|{metric}".encode()).hexdigest()[:8], 16)
            stats[framework][f"{metric}_ci"] = mean_bootstrap_ci(values, seed) if values else None

    eligible = [
        framework for framework, item in stats.items()
        if item["runs"] == REPETITIONS and item["correct"] == item["runs"]
    ]

    def winner(metric):
        separated = [
            framework for framework in eligible
            if all(
                framework == other
                or (
                    stats[framework][f"{metric}_ci"] is not None
                    and stats[other][f"{metric}_ci"] is not None
                    and stats[framework][f"{metric}_ci"][1] < stats[other][f"{metric}_ci"][0]
                )
                for other in eligible
            )
        ]
        return separated[0] if len(separated) == 1 else None

    rankings = {
        metric: {
            framework: rank
            for rank, framework in enumerate(
                sorted(
                    stats,
                    key=lambda name: (
                        stats[name][metric] is None,
                        stats[name][metric]
                        if stats[name][metric] is not None
                        else float("inf"),
                        name,
                    ),
                ),
                1,
            )
        }
        for metric in metrics
    }
    lines = [
        "# Native workflow comparison",
        "",
        f"Model: `{payloads[0]['model']}`; repetitions: {REPETITIONS} per framework.",
        "Correctness gates eligibility. Ranks are descriptive mean ordering; a winner requires all repetitions to pass and a strictly separated bootstrap 95% mean interval.",
        "Wall time includes model latency and orchestration. Framework overhead is the wall-minus-model residual, not CPU-only time.",
        "",
        "| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework residual ms |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for framework in sorted(stats):
        item = stats[framework]
        token_ci, wall_ci, model_ci = item["tokens_ci"], item["wall_ci"], item["model_ci"]
        if token_ci is None or wall_ci is None or model_ci is None:
            lines.append(f"| {framework} | {item['correct']}/{item['runs']} | N/A | — | N/A | — | N/A | — | N/A |")
            continue
        lines.append(
            f"| {framework} | {item['correct']}/{item['runs']} | {item['tokens']:.1f} ({token_ci[0]:.1f}–{token_ci[1]:.1f}) | {rankings['tokens'][framework]} | {item['wall']:.1f} ({wall_ci[0]:.1f}–{wall_ci[1]:.1f}) | {rankings['wall'][framework]} | {item['model']:.1f} ({model_ci[0]:.1f}–{model_ci[1]:.1f}) | {rankings['model'][framework]} | {item['overhead']:.1f} |"
        )
    lines.extend(["", "## Winners", ""])
    for metric, label in (("tokens", "Token efficiency"), ("wall", "End-to-end wall latency"), ("model", "Model-call latency")):
        selected = winner(metric)
        available = [name for name in stats if stats[name][metric] is not None]
        leader = min(available, key=lambda name: (stats[name][metric], name)) if available else "None"
        lines.append(f"- {label}: **{selected or 'No clear winner'}** (lowest observed mean: {leader}).")
    return "\n".join(lines) + "\n"


async def run():
    endpoint, key, model = config()
    all_rows = []
    payloads = []
    rows_by_framework = {framework: [] for framework in FRAMEWORKS}
    for rep in range(1, REPETITIONS + 1):
        order = list(FRAMEWORKS)
        random.Random(31415926 + rep).shuffle(order)
        for framework in order:
            try:
                row = await run_once(framework, endpoint, key, model, rep)
            except Exception as e:
                trace_path = save_attempt_trace(
                    root=HERE, suite="workflow_engines", framework=framework,
                    sample_id=f"rep-{rep}-error",
                    config={"model": model, "endpoint": endpoint,
                            "reasoning_effort": REASONING_EFFORT, "temperature": None,
                            "system": SYSTEM, "start_prompt": START_PROMPT,
                            "order_prompt": ORDER_PROMPT, "shipment_prompt": SHIPMENT_PROMPT,
                            "policy_prompt": POLICY_PROMPT,
                            "max_output_tokens": MAX_OUTPUT_TOKENS,
                            "max_model_calls": MAX_MODEL_CALLS,
                            "model_calls_per_stage": MAX_MODEL_CALLS_PER_STAGE},
                    result={"error": f"{type(e).__name__}: {e}"},
                )
                row = {
                    "framework": framework,
                    "repetition": rep,
                    "trace_path": trace_path,
                    "correct": False,
                    "error": f"{type(e).__name__}: {e}",
                    "total_tokens": 0,
                    "wall_ms": 0,
                    "model_latency_ms": 0,
                    "framework_overhead_ms": 0,
                }
            rows_by_framework[framework].append(row)
            all_rows.append(row)
            print(
                f"{framework} run={rep}/{REPETITIONS} {'PASS' if row['correct'] else 'FAIL'} tokens={row.get('total_tokens', 0)} wall_ms={row.get('wall_ms', 0)}",
                flush=True,
            )
    for framework, rows in rows_by_framework.items():
        payload = {
            "benchmark": "native dependent order workflow",
            "framework": framework,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "model": model,
            "endpoint_host": endpoint.split("/")[2] if "://" in endpoint else endpoint,
            "model_options": model_options(model),
            "requested_temperature": None,
            "max_output_tokens_per_call": MAX_OUTPUT_TOKENS,
            "max_model_calls_per_workflow": MAX_MODEL_CALLS,
            "retry_attempts": 0,
            "request_timeout_seconds": 180,
            "repetitions": REPETITIONS,
            "workflow": ["order", "shipment", "resolution policy"],
            "results": rows,
            "summary": summary(rows),
        }
        RESULTS.mkdir(parents=True, exist_ok=True)
        (RESULTS / f"{framework}.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf8"
        )
        payloads.append(payload)
        s = payload["summary"]
        (RESULTS / f"{framework}.md").write_text(
            f"# {framework}\n\nCorrect: {s['correct_runs']}/{s['runs']}. Mean tokens: {s['mean_total_tokens']}. Mean wall: {s['mean_wall_ms']} ms.\n",
            encoding="utf8",
        )
    rows = []
    for p in payloads:
        s = p["summary"]
        rows.append(
            f"| {p['framework']} | {s['correct_runs']}/{s['runs']} | {s['mean_total_tokens']} | {s['mean_wall_ms']} | {s['mean_model_latency_ms']} | {s['mean_framework_overhead_ms']} |"
        )
    (RESULTS / "COMPARISON.md").write_text(
        "# Native workflow comparison\n\n| Framework | Correct | Mean tokens | Mean wall ms | Mean model latency ms | Framework overhead ms |\n|---|---:|---:|---:|---:|---:|\n"
        + "\n".join(rows)
        + "\n",
        encoding="utf8",
    )
    (RESULTS / "COMPARISON.md").write_text(
        comparison_report(payloads), encoding="utf8"
    )
    return 0 if all(r.get("correct") for r in all_rows) else 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
