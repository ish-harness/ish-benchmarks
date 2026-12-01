"""Shared deterministic local runtime benchmark runner."""

from __future__ import annotations

import asyncio
import importlib
import json
import random
import statistics
import sys
import time
from pathlib import Path
from typing import Any
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from trace_utils import save_attempt_trace, to_jsonable

MODULE_ROOT = Path(__file__).resolve().parent
RESULTS = MODULE_ROOT / "results"
REPETITIONS = 200
WARMUPS = 20
PROMPT = "What is the weather in Oslo?"
SYSTEM = "Use lookup_weather for the requested city and report its result."
TOOL_NAME = "lookup_weather"
TOOL_DESCRIPTION = "Return the weather observation for a city."
TOOL_RESULT = "Oslo: 7 C, light rain."
TOOL_ARGUMENTS = {"city": "Oslo"}
FINAL_ANSWER = "Oslo is 7 C with light rain."


class NoopPersistence:
    """Exclude persistence cost from the orchestration microbenchmark."""

    async def start_trace(self, **kwargs: Any) -> None:
        pass

    async def log_span(self, *_args: Any, **_kwargs: Any) -> None:
        pass

    async def end_trace(self, **kwargs: Any) -> None:
        pass


def percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    if not ordered:
        raise ValueError("No measured samples")
    position = (len(ordered) - 1) * fraction
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    weight = position - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def summarize(samples: list[float], seed: int) -> dict[str, Any]:
    rng = random.Random(seed)
    means = [
        statistics.mean(rng.choices(samples, k=len(samples))) for _ in range(5000)
    ]
    return {
        "runs": len(samples),
        "mean_ms": round(statistics.mean(samples), 4),
        "p90_ms": round(percentile(samples, 0.90), 4),
        "iqr_ms": [
            round(percentile(samples, 0.25), 4),
            round(percentile(samples, 0.75), 4),
        ],
        "mean_bootstrap_95_ci_ms": [
            round(percentile(means, 0.025), 4),
            round(percentile(means, 0.975), 4),
        ],
        "min_ms": round(min(samples), 4),
        "max_ms": round(max(samples), 4),
    }


async def measure_once(implementation: str) -> dict[str, Any]:
    builder_module = {
        "ish": "ish_agent",
        "ish_blackboard": "ish_blackboard_agent",
    }[implementation]
    builder = importlib.import_module(builder_module)
    agent = builder.build_agent(
        system=SYSTEM,
        tool_name=TOOL_NAME,
        tool_description=TOOL_DESCRIPTION,
        tool_result=TOOL_RESULT,
        tool_arguments=TOOL_ARGUMENTS,
        expected_city=TOOL_ARGUMENTS["city"],
        final_answer=FINAL_ANSWER,
        persistence=NoopPersistence(),
    )
    started = time.perf_counter_ns()
    result = await agent.run(PROMPT)
    elapsed = (time.perf_counter_ns() - started) / 1_000_000
    model = agent.model
    calls = len(getattr(model, "call_history", []))
    tool_calls = int(getattr(result, "tool_calls_count", 0) or 0)
    content = str(getattr(result, "content", ""))
    return {
        "elapsed_ms": elapsed,
        "correct": "7 C" in content and "light rain" in content,
        "model_calls": calls,
        "tool_calls": tool_calls,
        "history": to_jsonable(getattr(result, "history", [])),
        "model_requests": to_jsonable(getattr(model, "call_history", [])),
        "model_responses": to_jsonable(getattr(model, "responses", [])),
        "answer": content,
    }


async def run(repetitions: int = REPETITIONS, warmups: int = WARMUPS) -> dict[str, Any]:
    seed = 20261107
    rng = random.Random(seed)
    implementations = {"ish": "ish", "ish_blackboard": "ish_blackboard"}
    samples: dict[str, list[float]] = {name: [] for name in implementations}
    trace_paths: dict[str, list[str]] = {name: [] for name in implementations}
    warmup_trace_paths: dict[str, list[str]] = {name: [] for name in implementations}

    async def measure_validated(name: str, phase: str, repetition: int) -> tuple[float, str]:
        sample = await measure_once(implementations[name])
        trace_path = save_attempt_trace(
            root=MODULE_ROOT, suite="local_runtime", framework=name,
            sample_id=f"{phase.lower()}-{repetition}",
            config={"system": SYSTEM, "prompt": PROMPT, "tool_name": TOOL_NAME,
                    "tool_description": TOOL_DESCRIPTION, "tool_arguments": TOOL_ARGUMENTS,
                    "tool_result": TOOL_RESULT, "implementation": implementations[name],
                    "uses_network": False},
            result={"correct": sample["correct"], "model_calls": sample["model_calls"],
                    "tool_calls": sample["tool_calls"], "history": sample["history"],
                    "model_requests": sample["model_requests"],
                    "model_responses": sample["model_responses"], "answer": sample["answer"],
                    "elapsed_ms": sample["elapsed_ms"]},
        )
        sample["trace_path"] = trace_path
        if (
            not sample["correct"]
            or sample["model_calls"] != 2
            or sample["tool_calls"] != 1
        ):
            raise RuntimeError(f"{phase} contract failed for {name}: {sample}")
        return sample["elapsed_ms"], trace_path

    # Interleave each pair in a reproducibly randomized order to reduce bias
    # from machine load, thermal drift, or other time-dependent effects.
    for warmup_index in range(warmups):
        order = list(implementations)
        rng.shuffle(order)
        for name in order:
            _, trace_path = await measure_validated(name, "Warmup", warmup_index + 1)
            warmup_trace_paths[name].append(trace_path)
    for repetition in range(repetitions):
        order = list(implementations)
        rng.shuffle(order)
        for name in order:
            elapsed_ms, trace_path = await measure_validated(name, "Replay", repetition + 1)
            samples[name].append(elapsed_ms)
            trace_paths[name].append(trace_path)

    return {
        "benchmark": "ISH local deterministic replay microbenchmark",
        "repetitions": repetitions,
        "warmups": warmups,
        "paired_order_randomization_seed": seed,
        "results": {
            name: {
                "implementation": implementations[name],
                "correct_runs": repetitions,
                "samples_ms": [round(value, 4) for value in values],
                "trace_paths": trace_paths[name],
                "warmup_trace_paths": warmup_trace_paths[name],
                "summary": summarize(values, 20261105),
                "contract": {
                    "model_calls_per_run": 2,
                    "tool_calls_per_run": 1,
                    "uses_network": False,
                    "uses_persistence": False,
                },
            }
            for name, values in samples.items()
        },
    }


def render_report(payload: dict[str, Any]) -> str:
    lines = [
        "# Local runtime benchmark",
        "",
        f"Runs: {payload['repetitions']}; warmups: {payload['warmups']}",
        f"Paired order randomized with seed: {payload['paired_order_randomization_seed']}",
        "",
        "| Implementation | Correct | Mean ms | p90 ms | 95% CI |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, row in payload["results"].items():
        summary = row["summary"]
        ci = summary["mean_bootstrap_95_ci_ms"]
        lines.append(
            f"| {name} | {row['correct_runs']}/{payload['repetitions']} | {summary['mean_ms']:.4f} | {summary['p90_ms']:.4f} | {ci[0]:.4f}–{ci[1]:.4f} |"
        )
    summaries = {name: row["summary"] for name, row in payload["results"].items()}
    ordered = sorted(summaries, key=lambda name: summaries[name]["mean_ms"])
    winner = "No clear winner"
    for candidate in ordered:
        if all(
            candidate == other
            or summaries[candidate]["mean_bootstrap_95_ci_ms"][1]
            < summaries[other]["mean_bootstrap_95_ci_ms"][0]
            for other in summaries
        ):
            winner = candidate
            break
    lower_mean = ordered[0]
    lines.extend(
        [
            "",
            f"Mean-latency winner: **{winner}**; lowest observed mean: {lower_mean}.",
            "",
            "This deterministic local replay isolates harness overhead and uses no network or live model.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    payload = asyncio.run(run())
    RESULTS.mkdir(parents=True, exist_ok=True)
    path = RESULTS / "local-runtime.json"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    report = render_report(payload)
    path.with_suffix(".md").write_text(report, encoding="utf-8")
    (RESULTS / "COMPARISON.md").write_text(report, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
