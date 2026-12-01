#!/usr/bin/env python3
"""Compare paired ISh Blackboard LongBench result sets and trace telemetry."""

from __future__ import annotations

import argparse
import gzip
import json
import math
import statistics
from collections import Counter
from pathlib import Path
from typing import Any


def percentile(values: list[float], fraction: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = max(0, math.ceil(fraction * len(ordered)) - 1)
    return ordered[index]


def metric(rows: list[dict[str, Any]], key: str) -> dict[str, float]:
    values = [float(row.get(key, 0) or 0) for row in rows]
    return {
        "mean": statistics.fmean(values) if values else 0.0,
        "p90": percentile(values, 0.90),
        "max": max(values, default=0.0),
    }


def read_results(path: Path) -> list[dict[str, Any]]:
    values = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(values, dict):
        values = values.get("results", values.get("runs", []))
    return [row for row in values if row.get("framework") == "ish_blackboard"]


def read_traces(path: Path) -> dict[str, dict[str, Any]]:
    rows = {}
    if not path.exists():
        return rows
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                item = json.loads(line)
                rows[item["task_id"]] = item
    return rows


def trace_summary(traces: dict[str, dict[str, Any]], candidate_rows: list[dict[str, Any]]) -> dict[str, Any]:
    tools: Counter[str] = Counter()
    full_read_calls = full_read_chars = returned_chars = 0
    if traces:
        for item in traces.values():
            capture = item.get("trace_capture", {})
            if capture.get("schema_version") == 2:
                result = capture.get("result", {})
                stats = result.get("blackboard_telemetry", {})
                full_read_calls += int(stats.get("full_read_calls", 0) or 0)
                full_read_chars += int(stats.get("full_read_characters", 0) or 0)
                returned_chars += int(stats.get("returned_characters", 0) or 0)
                for event in result.get("history", []):
                    for call in event.get("tool_calls", []) or []:
                        name = call.get("name") or call.get("function", {}).get("name")
                        if name:
                            tools[name] += 1
            else:
                for event in capture.get("events", []):
                    if event.get("type") == "tool_call":
                        tools[event.get("tool", "unknown")] += 1
                    if event.get("type") == "tool_call_result":
                        output = event.get("output", "")
                        if event.get("tool") == "_r_ctx":
                            full_read_calls += 1
                            full_read_chars += len(output)
                        returned_chars += len(output)
    else:
        for row in candidate_rows:
            stats = row.get("blackboard_telemetry", {})
            full_read_calls += int(stats.get("full_read_calls", 0) or 0)
            full_read_chars += int(stats.get("full_read_characters", 0) or 0)
            returned_chars += int(stats.get("returned_characters", 0) or 0)
    return {
        "trace_tasks": len(traces),
        "tool_calls": dict(tools),
        "full_read_calls": full_read_calls,
        "full_read_characters": full_read_chars,
        "returned_characters": returned_chars,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-dir", type=Path, required=True)
    parser.add_argument("--candidate-dir", type=Path, required=True)
    args = parser.parse_args()

    baseline = read_results(args.baseline_dir / "ish_blackboard_results.json")
    candidate = read_results(args.candidate_dir / "results_1rounds.json")
    old_by_id = {row["task_id"]: row for row in baseline}
    new_by_id = {row["task_id"]: row for row in candidate}
    paired_ids = sorted(old_by_id.keys() & new_by_id.keys())
    old_paired = [old_by_id[task_id] for task_id in paired_ids]
    new_paired = [new_by_id[task_id] for task_id in paired_ids]
    same_correct = sum(bool(old_by_id[i]["correct"]) == bool(new_by_id[i]["correct"]) for i in paired_ids)
    baseline_only = [i for i in paired_ids if old_by_id[i]["correct"] and not new_by_id[i]["correct"]]
    candidate_only = [i for i in paired_ids if new_by_id[i]["correct"] and not old_by_id[i]["correct"]]

    old_trace = read_traces(args.baseline_dir / "traces" / "ish_blackboard.jsonl.gz")
    new_trace = read_traces(args.candidate_dir / "traces" / "ish_blackboard.jsonl.gz")
    candidate_trace = trace_summary(new_trace, candidate)
    baseline_trace = trace_summary(old_trace, baseline)
    candidate_empty = [
        row["task_id"]
        for row in candidate
        if not (row.get("full_answer") or "").strip()
    ]
    errors = Counter(
        "429" if "429" in str(row.get("error", "")) else "other"
        for row in candidate
        if row.get("error")
    )

    summary = {
        "baseline_tasks": len(baseline),
        "candidate_tasks": len(candidate),
        "paired_tasks": len(paired_ids),
        "baseline_accuracy": sum(bool(row["correct"]) for row in old_paired) / len(old_paired) if old_paired else 0,
        "candidate_accuracy": sum(bool(row["correct"]) for row in new_paired) / len(new_paired) if new_paired else 0,
        "paired_same_outcome": same_correct,
        "baseline_only_correct": baseline_only,
        "candidate_only_correct": candidate_only,
        "baseline_tokens": metric(old_paired, "total_tokens"),
        "candidate_tokens": metric(new_paired, "total_tokens"),
        "baseline_wall_ms": metric(old_paired, "wall_ms"),
        "candidate_wall_ms": metric(new_paired, "wall_ms"),
        "baseline_model_ms": metric(old_paired, "model_ms"),
        "candidate_model_ms": metric(new_paired, "model_ms"),
        "baseline_blackboard_trace": baseline_trace,
        "candidate_blackboard_trace": candidate_trace,
        "candidate_empty_answers": candidate_empty,
        "candidate_errors": dict(errors),
    }
    out_json = args.candidate_dir / "comparison_to_traced_100_20261112_v3.json"
    out_md = args.candidate_dir / "comparison_to_traced_100_20261112_v3.md"
    out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    lines = [
        "# ISh Blackboard: paired before/after comparison",
        "",
        "This compares the new Rust-backed retrieval configuration with the saved traced run on intersecting task IDs. It is a within-framework before/after comparison; it is not a rerun of the competitor arms and must not be presented as a fresh cross-framework ranking.",
        "",
        f"- Paired task IDs: {len(paired_ids)} (baseline {len(baseline)}, candidate {len(candidate)})",
        f"- Accuracy: {summary['baseline_accuracy']:.1%} → {summary['candidate_accuracy']:.1%}",
        f"- Paired outcomes unchanged: {same_correct}/{len(paired_ids)}; baseline-only correct: {len(baseline_only)}; candidate-only correct: {len(candidate_only)}",
        f"- Candidate empty answers: {len(candidate_empty)}; errors: {sum(errors.values())} ({dict(errors)})",
        f"- Candidate tasks at the 20-call limit: {sum(int(row.get('model_calls', 0) or 0) >= 20 for row in candidate)}/100",
        "",
        "## Resource metrics",
        "",
        "| Metric | Baseline mean | Candidate mean | Baseline p90 | Candidate p90 | Baseline max | Candidate max |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, key in [("Total tokens", "tokens"), ("Wall time (ms)", "wall_ms"), ("Model time (ms)", "model_ms")]:
        old = summary[f"baseline_{key}"]
        new = summary[f"candidate_{key}"]
        lines.append(f"| {label} | {old['mean']:,.0f} | {new['mean']:,.0f} | {old['p90']:,.0f} | {new['p90']:,.0f} | {old['max']:,.0f} | {new['max']:,.0f} |")
    lines.extend([
        "",
        "## Blackboard trace counters",
        "",
        "| Counter | Baseline | Candidate |",
        "|---|---:|---:|",
        f"| Full reads | {baseline_trace['full_read_calls']} | {candidate_trace['full_read_calls']} |",
        f"| Characters returned by full-document reads | {baseline_trace['full_read_characters']:,} | {candidate_trace['full_read_characters']:,} |",
        f"| Characters returned by document retrieval | {baseline_trace['returned_characters']:,} | {candidate_trace['returned_characters']:,} |",
        f"| Candidate Rust-index calls | {candidate_trace['tool_calls'].get('blackboard', 0)} |",
        "",
        "## Accuracy transitions",
        "",
        f"- Baseline correct, candidate incorrect: {', '.join(f'`{i}`' for i in baseline_only) or 'none'}",
        f"- Candidate correct, baseline incorrect: {', '.join(f'`{i}`' for i in candidate_only) or 'none'}",
        "",
        "Baseline and candidate model sampling may vary because no seed or temperature was set. Interpret paired deltas with that run-to-run variability in mind.",
        "",
    ])
    out_md.write_text("\n".join(lines), encoding="utf-8")
    print(out_md)
    print(out_json)


if __name__ == "__main__":
    main()
