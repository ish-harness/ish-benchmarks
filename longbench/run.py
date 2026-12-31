#!/usr/bin/env python3
"""LongBench-v2 tool-use comparison across five framework adapters."""

from __future__ import annotations

import argparse
import asyncio
import gzip
import hashlib
import importlib
import json
import os
import random
import sys
import time
import hashlib
from collections import Counter
from pathlib import Path
from typing import Any

from dotenv import dotenv_values
from ish import DocumentIndex as _IshDocumentIndex
from ish.types import DocumentQuery
from trace_utils import new_trace_capture, to_jsonable

MODULE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = MODULE_ROOT.parent.parent
TASKS_PATH = MODULE_ROOT / "tasks_50.json"
RESULTS_DIR = MODULE_ROOT / "results"
RESULT_FILE = RESULTS_DIR / "results_1round.json"
REPORT_FILE = RESULTS_DIR / "README_1round.md"

class DocumentIndex:
    """Port of the 0.1.0 `ish.context.document.DocumentIndex(source)` onto the 0.2.1 `ish.DocumentIndex`
    object (Rust parsing, indexing and retrieval; default output limits are the Rust defaults in all versions)."""

    def __init__(self, source: str):
        self._index = _IshDocumentIndex(source)

    def inspect(self) -> str:
        return self._index.inspect()

    def search(self, query: str, limit: int = 6) -> str:
        return self._index.search(query, limit=limit)

    def compare(self, queries: list[tuple[str, str]], limit_each: int = 1) -> str:
        return self._index.compare(
            [DocumentQuery(label=label, query=query) for label, query in queries], limit_each=limit_each,
        )

    def read(self, start_line: int = 1, end_line: int | None = None, path: str | None = None, full: bool = False) -> str:
        options: dict[str, Any] = {"start_line": start_line, "full": full}
        if end_line is not None:
            options["end_line"] = end_line
        if path is not None:
            options["path"] = path
        return self._index.read(**options)


FRAMEWORKS = [
    "ish",
    "ish_blackboard",
    "deepagents",
    "google_adk",
    "langchain_react",
]
MAX_MODEL_CALLS = 20


def load_config() -> tuple[str, str, str]:
    values: dict[str, Any] = {}
    for p in (MODULE_ROOT / ".env", REPO_ROOT / ".env"):
        if p.exists():
            values.update(dotenv_values(p))
    endpoint = values.get("AZURE_AI_ENDPOINT") or os.getenv("AZURE_AI_ENDPOINT") or os.getenv("OPENAI_BASE_URL")
    key = values.get("AZURE_AI_KEY") or os.getenv("AZURE_AI_KEY") or os.getenv("OPENAI_API_KEY")
    model = values.get("AZURE_AI_MODEL") or os.getenv("AZURE_AI_MODEL") or os.getenv("OPENAI_MODEL_NAME")
    if not endpoint or not key or not model:
        raise RuntimeError("Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL in .env")
    return endpoint.rstrip("/"), key, model


import re

def check_answer(output_text: str, target: str) -> bool:
    """Use the official LongBench-v2 final-answer format and compare the label."""
    if not output_text:
        return False
    target = target.strip().upper()
    normalized = output_text.replace("*", "")
    match = re.search(r"The correct answer is \(([A-D])\)", normalized)
    if match is None:
        match = re.search(r"The correct answer is ([A-D])", normalized)
    return bool(match and match.group(1) == target)


async def run_task_framework(
    task: dict[str, Any],
    framework_name: str,
    endpoint: str,
    key: str,
    model_name: str,
    capture_trace: bool = False,
) -> dict[str, Any]:
    usage = {
        "total_tokens": 0,
        "model_calls": 0,
        "model_latency_ms": 0.0,
        "tool_calls": 0,
        "capture_trace_enabled": capture_trace,
    }
    retrieval_telemetry: dict[str, Any] = {"calls": {}, "returned_characters": {}, "search_no_hits": 0, "events": []}
    document_index = DocumentIndex(task["context"])
    doc_lines = task["context"].splitlines() or [""]

    def record_tool_output(name: str, output: str, **tool_input: Any) -> str:
        retrieval_telemetry["calls"][name] = retrieval_telemetry["calls"].get(name, 0) + 1
        retrieval_telemetry["returned_characters"][name] = retrieval_telemetry["returned_characters"].get(name, 0) + len(output)
        if name == "search_document" and output.startswith("No indexed passages matched"):
            retrieval_telemetry["search_no_hits"] += 1
        retrieval_telemetry["events"].append({
            "time_unix_ns": time.time_ns(),
            "tool": name,
            "input": tool_input,
            "output": output,
        })
        return output

    def search_document(query: str) -> str:
        """Search the document for lines containing the query string (case-insensitive)."""
        usage["tool_calls"] += 1
        return record_tool_output("search_document", document_index.search(query, limit=8), query=query, limit=8)

    def inspect_document() -> str:
        """Show the document format, size, top-level structure, and a short preview."""
        usage["tool_calls"] += 1
        return record_tool_output("inspect_document", document_index.inspect())

    def read_document_path(path: str) -> str:
        """Read a JSON Pointer or dotted/bracket path from parsed JSON or YAML."""
        usage["tool_calls"] += 1
        return record_tool_output("read_document_path", document_index.read(path=path), path=path)

    def compare_document_choices(
        question: str,
        choice_A: str,
        choice_B: str,
        choice_C: str,
        choice_D: str,
    ) -> str:
        """Compare labeled answer choices against the same indexed source in one retrieval call."""
        usage["tool_calls"] += 1
        queries = [
            (label, f"{question} {choice}")
            for label, choice in zip("ABCD", (choice_A, choice_B, choice_C, choice_D))
        ]
        output = document_index.compare(queries, limit_each=1)
        return record_tool_output("compare_document_choices", output, question=question, choices=dict(zip("ABCD", (choice_A, choice_B, choice_C, choice_D))))

    def read_document_lines(start_line: int, end_line: int) -> str:
        """Read a line range from the document (clamped to max 150 lines and 20,000 characters)."""
        usage["tool_calls"] += 1
        s = max(1, start_line)
        e = min(len(doc_lines), max(s, end_line))
        if e - s > 150:
            e = s + 150
        slice_lines = []
        total_chars = 0
        for i in range(s, e + 1):
            line_text = doc_lines[i - 1]
            if len(line_text) > 4000:
                line_text = line_text[:4000] + "... [truncated long line]"
            slice_lines.append(f"{i} | {line_text}")
            total_chars += len(line_text)
            if total_chars > 20000:
                slice_lines.append("... [truncated to prevent rate limit overflow]")
                break
        return record_tool_output("read_document_lines", "\n".join(slice_lines), start_line=start_line, end_line=end_line)

    # Keep the shared task tools identical to the archived v3 run. Framework-native
    # tools remain available according to each adapter; Blackboard receives its
    # Context configuration through its adapter as a design-specific capability.
    tools_list = [search_document, read_document_lines]

    prompt = (
        f"{task['question']}\n\n"
        f"Choices:\n"
        f"A: {task.get('choice_A', '')}\n"
        f"B: {task.get('choice_B', '')}\n"
        f"C: {task.get('choice_C', '')}\n"
        f"D: {task.get('choice_D', '')}\n\n"
        f"Use tools to search and read the document to determine the correct answer, "
        f"then finish with exactly `The correct answer is (X).`, replacing X with A, B, C, or D."
    )
    system_instruction = (
        "You are a precise technical reasoning assistant. Always search and read evidence before selecting your answer."
    )

    trace_context = {"longbench_document": task["context"]} if framework_name == "ish_blackboard" else None
    if capture_trace:
        usage["trace_capture"] = new_trace_capture(
            framework_name,
            prompt,
            system_instruction,
            model_name,
            MAX_MODEL_CALLS,
            [search_document, read_document_lines],
            context_data=trace_context,
        )

    mod_name = f"{framework_name}_agent"
    wall_start = time.perf_counter()
    error_msg = ""
    try:
        mod = importlib.import_module(mod_name)
        wall_start = time.perf_counter()
        adapter_args = {
            "tools_list": tools_list,
            "prompt": prompt,
            "system_instruction": system_instruction,
            "endpoint": endpoint,
            "key": key,
            "model_name": model_name,
            "max_model_calls": MAX_MODEL_CALLS,
            "usage": usage,
        }
        if framework_name == "ish_blackboard":
            adapter_args["context_data"] = {"longbench_document": task["context"]}
        content = await mod.execute_task(**adapter_args)
    except Exception as e:
        content = f"ERROR: {type(e).__name__}: {e}"
        error_msg = str(e)
    wall_ms = (time.perf_counter() - wall_start) * 1000

    target = str(task.get("answer", "")).strip().upper()
    correct = check_answer(content, target) if not error_msg else False
    overhead_ms = max(0.0, wall_ms - usage["model_latency_ms"])
    trace_capture = usage.get("trace_capture") if capture_trace else None
    if capture_trace and trace_capture is None:
        # Keep an auditable record even if importing or constructing an adapter fails.
        trace_capture = new_trace_capture(
            framework_name,
            prompt,
            system_instruction,
            model_name,
            MAX_MODEL_CALLS,
            [search_document, read_document_lines],
            context_data=trace_context,
        )
    if trace_capture is not None:
        trace_capture["benchmark_tool_events"] = to_jsonable(retrieval_telemetry["events"])
        trace_capture.setdefault("result", {})["runner_outcome"] = {
            "content": content,
            "error": error_msg,
            "target": target,
        }

    row = {
        "task_id": task["_id"],
        "domain": task.get("domain", ""),
        "sub_domain": task.get("sub_domain", ""),
        "framework": framework_name,
        "target": target,
        "correct": correct,
        "total_tokens": usage["total_tokens"],
        "reasoning_tokens": usage.get("reasoning_tokens", 0),
        "model_calls": usage["model_calls"],
        "tool_calls": usage["tool_calls"],
        "wall_ms": wall_ms,
        "model_ms": usage["model_latency_ms"],
        "overhead_ms": overhead_ms,
        "error": error_msg,
        "answer_preview": content[:160].replace("\n", " "),
        "full_answer": content,
        "blackboard_telemetry": usage.get("blackboard_telemetry", {}),
        "benchmark_tool_telemetry": {key: value for key, value in retrieval_telemetry.items() if key != "events"},
        "completion_reason": usage.get(
            "completion_reason",
            "error" if error_msg else "completed" if content else "empty_final",
        ),
        "trace_capture": trace_capture,
    }
    return row


def write_report(results: list[dict[str, Any]], model_name: str, num_tasks: int) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULT_FILE.write_text(json.dumps(results, indent=2), encoding="utf-8")

    # Aggregate stats per framework
    framework_stats: dict[str, dict[str, Any]] = {}
    for r in results:
        fw = r["framework"]
        if fw not in framework_stats:
            framework_stats[fw] = {
                "runs": 0,
                "correct": 0,
                "tokens": [],
                "wall_ms": [],
                "model_ms": [],
                "overhead_ms": [],
                "calls": [],
                "tool_calls": [],
                "used_tools": 0,
            }
        st = framework_stats[fw]
        st["runs"] += 1
        if r["correct"]:
            st["correct"] += 1
        st["tokens"].append(r["total_tokens"])
        st["wall_ms"].append(r["wall_ms"])
        st["model_ms"].append(r["model_ms"])
        st["overhead_ms"].append(r["overhead_ms"])
        st["calls"].append(r["model_calls"])
        st["tool_calls"].append(r["tool_calls"])
        st["used_tools"] += r["tool_calls"] > 0

    import numpy as np

    selected_tasks = json.loads(TASKS_PATH.read_text(encoding="utf-8"))[:num_tasks]
    difficulty_counts = Counter(task.get("difficulty", "unknown") for task in selected_tasks)
    length_counts = Counter(task.get("length", "unknown") for task in selected_tasks)
    difficulty_summary = ", ".join(f"{count} {label}" for label, count in sorted(difficulty_counts.items()))
    length_summary = ", ".join(f"{count} {label}" for label, count in sorted(length_counts.items()))
    failed_runs = sum(bool(result.get("error")) for result in results)

    lines = [
        "# LongBench-v2 Tool-Use Harness Comparison",
        "",
        f"- **Benchmark**: first {num_tasks} canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)",
        f"- **Model**: `{model_name}` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`",
        f"- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared {MAX_MODEL_CALLS}-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.",
        "- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.",
        "- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.",
        f"- **Live Runs**: {len(results)} across {len(set(r.get('round', 1) for r in results))} round(s)",
        f"- **Failed runs**: {failed_runs}; failed runs are scored incorrect and must be distinguished from completed answers.",
        "- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.",
        f"- The selected first {num_tasks} items are canonical dataset rows ({difficulty_summary}; {length_summary}). Results describe this subset only.",
        "",
        "## Summary Scorecard",
        "",
        "| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for fw in FRAMEWORKS:
        if fw not in framework_stats:
            continue
        st = framework_stats[fw]
        n = st["runs"]
        acc = (st["correct"] / n * 100) if n else 0.0
        mean_tok = float(np.mean(st["tokens"])) if st["tokens"] else 0.0
        mean_agent = float(np.mean(st["overhead_ms"])) if st["overhead_ms"] else 0.0
        mean_wall = float(np.mean(st["wall_ms"])) if st["wall_ms"] else 0.0
        mean_model = float(np.mean(st["model_ms"])) if st["model_ms"] else 0.0
        avg_calls = float(np.mean(st["calls"])) if st["calls"] else 0.0
        tool_rate = st["used_tools"] / n * 100 if n else 0.0
        mean_tool_calls = float(np.mean(st["tool_calls"])) if st["tool_calls"] else 0.0
        lines.append(f"| **`{fw}`** | **{acc:.1f}%** ({st['correct']}/{n}) | {tool_rate:.1f}% | {mean_tool_calls:.1f} | {mean_tok:,.0f} | {mean_wall:.1f} ms | {mean_model:.1f} ms | {mean_agent:.1f} ms | {avg_calls:.1f} |")

    comparison_frameworks = FRAMEWORKS
    leader_values = {
        "Accuracy": {fw: framework_stats[fw]["correct"] / framework_stats[fw]["runs"] for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["runs"]},
        "Mean tokens": {fw: float(np.mean(framework_stats[fw]["tokens"])) for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["tokens"]},
        "Mean wall time": {fw: float(np.mean(framework_stats[fw]["wall_ms"])) for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["wall_ms"]},
        "Mean model time": {fw: float(np.mean(framework_stats[fw]["model_ms"])) for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["model_ms"]},
        "Mean agent + tool residual": {fw: float(np.mean(framework_stats[fw]["overhead_ms"])) for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["overhead_ms"]},
        "Tool use rate": {fw: framework_stats[fw]["used_tools"] / framework_stats[fw]["runs"] for fw in comparison_frameworks if fw in framework_stats and framework_stats[fw]["runs"]},
    }
    lines.extend(["", "## Metric Leaders", "", "No composite winner is declared; correctness, token use, and latency are separate outcomes.", ""])
    for metric, values in leader_values.items():
        best = (max if metric in {"Accuracy", "Tool use rate"} else min)(values.values())
        leaders = [fw for fw, value in values.items() if value == best]
        display = f"{best * 100:.1f}%" if metric in {"Accuracy", "Tool use rate"} else (f"{best:,.0f}" if metric == "Mean tokens" else f"{best:.1f} ms")
        lines.append(f"- **{metric}**: {', '.join(f'`{fw}`' for fw in leaders)} ({display})")

    lines.extend([
        "",
        "## Task-Level Detail (Recent Sample)",
        "",
        "| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |",
        "|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|",
    ])
    for r in results[-25:]:
        c_str = "✅" if r["correct"] else "❌"
        lines.append(f"| {r.get('round', 1)} | `{r['task_id'][:8]}` | {r['domain'][:20]} | `{r['framework']}` | {r['target']} | {c_str} | {r['tool_calls']} | {r['model_calls']} | {r['total_tokens']:,} | {r['wall_ms']:.0f} | {r['model_ms']:.0f} | {r['overhead_ms']:.0f} |")

    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


async def main() -> None:
    global RESULT_FILE, REPORT_FILE, RESULTS_DIR, TASKS_PATH
    parser = argparse.ArgumentParser(description="Run LongBench-v2 benchmark across 5 frameworks.")
    parser.add_argument("--tasks", type=int, default=50, help="Number of tasks to evaluate (default: 50)")
    parser.add_argument("--rounds", type=int, default=1, help="Fresh independent runs per task and framework")
    parser.add_argument("--fresh", action="store_true", help="Start a fresh results file for this run")
    parser.add_argument("--frameworks", nargs="+", default=FRAMEWORKS, help="Frameworks to run")
    parser.add_argument("--rerun-errors", action="store_true", help="Rerun any tasks that had errors in previous runs")
    parser.add_argument("--rescore", action="store_true", help="Rescore existing results using updated check_answer logic")
    parser.add_argument("--force", action="store_true", help="Force re-run for specified frameworks, clearing existing runs")
    parser.add_argument("--task-file", type=Path, default=TASKS_PATH, help="JSON task list to run")
    parser.add_argument("--output-dir", type=Path, default=RESULTS_DIR, help="Isolated output directory for results and traces")
    parser.add_argument("--preserve-task-order", action="store_true", help="Run tasks in the order supplied by the task file")
    args = parser.parse_args()
    # Trace capture is mandatory for benchmark runs so each result can be audited.
    args.trace = True

    RESULTS_DIR = args.output_dir.resolve()
    TASKS_PATH = args.task_file.resolve()
    RESULT_FILE = RESULTS_DIR / f"results_{args.rounds}rounds.json"
    REPORT_FILE = RESULTS_DIR / f"README_{args.rounds}rounds.md"

    endpoint, key, model_name = load_config()
    all_tasks = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
    tasks = all_tasks[:args.tasks]

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    trace_paths = {
        framework: RESULTS_DIR / "traces" / f"{framework}.jsonl.gz"
        for framework in args.frameworks
    } if args.trace else {}
    for trace_path in trace_paths.values():
        trace_path.parent.mkdir(parents=True, exist_ok=True)
    task_file_sha256 = hashlib.sha256(TASKS_PATH.read_bytes()).hexdigest()
    run_metadata = {
        "run_id": RESULTS_DIR.name,
        "benchmark": "THUDM LongBench-v2 custom tool-mediated run; not official direct-answer leaderboard protocol",
        "task_file": str(TASKS_PATH),
        "task_file_sha256": task_file_sha256,
        "task_count": len(tasks),
        "task_ids": [task["_id"] for task in tasks],
        "preserve_task_order": args.preserve_task_order,
        "frameworks": list(args.frameworks),
        "model_name": model_name,
        "max_model_calls": MAX_MODEL_CALLS,
        "temperature": "omitted",
        "sampling_seed": None,
        "trace_path": str(next(iter(trace_paths.values()))) if len(trace_paths) == 1 else None,
        "trace_paths": {framework: str(path) for framework, path in trace_paths.items()},
        "trace_expected_records": {framework: len(tasks) * args.rounds for framework in args.frameworks} if args.trace else {},
        "trace_records_written": {framework: 0 for framework in args.frameworks} if args.trace else {},
        "trace_complete": False if args.trace else None,
        "started_at_unix": time.time(),
    }
    (RESULTS_DIR / "run_metadata.json").write_text(json.dumps(run_metadata, indent=2), encoding="utf-8")

    print(f"=== Starting LongBench-v2 Evaluation on {len(tasks)} Tasks across {len(args.frameworks)} Frameworks ===")
    print(f"Model: {model_name} | Endpoint: {endpoint}\n")

    results: list[dict[str, Any]] = []
    # If existing results exist, resume from them
    res_file = RESULT_FILE
    if res_file.exists() and not args.force and not args.fresh:
        try:
            results = json.loads(res_file.read_text(encoding="utf-8"))
            print(f"Loaded {len(results)} existing results from {res_file}")
        except Exception:
            results = []

    if args.rescore:
        print("Rescoring existing results using updated THUDM standard check_answer function...")
        for r in results:
            text_to_eval = r.get("full_answer") or r.get("answer_preview", "")
            if r.get("error"):
                r["correct"] = False
            else:
                r["correct"] = check_answer(text_to_eval, r["target"])
        write_report(results, model_name, len(tasks))
        print(f"Rescored {len(results)} runs and updated {REPORT_FILE}")
        return

    if args.force:
        old_count = len(results)
        results = [r for r in results if r["framework"] not in args.frameworks]
        print(f"--force: Cleared {old_count - len(results)} runs for {args.frameworks}. Retained {len(results)} runs.")

    if args.rerun_errors:
        old_count = len(results)
        # Drop error results for the frameworks we are running so they get re-executed
        results = [r for r in results if not (r.get("error") and r["framework"] in args.frameworks)]
        print(f"--rerun-errors: Cleared {old_count - len(results)} failed runs for frameworks {args.frameworks}. Active results: {len(results)}")

    done_keys = {(r.get("round", 1), r["task_id"], r["framework"]) for r in results}

    start_all = time.perf_counter()
    for run_round in range(1, args.rounds + 1):
        round_tasks = list(tasks)
        if not args.preserve_task_order:
            random.Random(20261110 + run_round).shuffle(round_tasks)
        run_metadata["execution_order_ids"] = [task["_id"] for task in round_tasks]
        framework_order_rng = random.Random(20300101 + run_round)
        print(f"\n========== ROUND {run_round}/{args.rounds} ==========")
        for task_idx, task in enumerate(round_tasks, 1):
            print(f"\n--- Task {task_idx}/{len(round_tasks)}: [{task['_id']}] ({task.get('domain', '')} - {task.get('sub_domain', '')}) ---")
            round_frameworks = list(args.frameworks)
            framework_order_rng.shuffle(round_frameworks)
            for fw in round_frameworks:
                if (run_round, task["_id"], fw) in done_keys:
                    print(f"  [{fw}] already completed, skipping.")
                    continue
                print(f"  Running [{fw}]...", end="", flush=True)
                res = await run_task_framework(
                    task, fw, endpoint, key, model_name, capture_trace=args.trace
                )
                res["round"] = run_round
                trace_capture = res.pop("trace_capture", None)
                trace_path = trace_paths.get(fw)
                if trace_path:
                    trace_capture = trace_capture or new_trace_capture(
                        fw,
                        "",
                        "",
                        model_name,
                        MAX_MODEL_CALLS,
                        [],
                    )
                    trace_result = trace_capture.setdefault("result", {})
                    trace_result["runner_outcome"] = {
                        "content": res.get("full_answer", ""),
                        "error": res.get("error", ""),
                        "target": res.get("target", ""),
                        "correct": res.get("correct", False),
                    }
                    history = trace_result.get("history", [])
                    trace_events = [{
                        "index": 0,
                        "time_unix_ns": int(time.time_ns()),
                        "type": "adapter_config",
                        "framework": fw,
                        "config": {
                            "model_name": model_name,
                            "max_model_calls": MAX_MODEL_CALLS,
                            "task_file_sha256": task_file_sha256,
                        },
                    }]
                    for message_index, message in enumerate(history, 1):
                        role = (
                            message.get("role")
                            or message.get("type")
                            or message.get("author")
                            or "unknown"
                        ) if isinstance(message, dict) else "unknown"
                        trace_events.append({
                            "index": message_index,
                            "time_unix_ns": int(time.time_ns()),
                            "type": f"{role}_message",
                            "message": message,
                        })
                    next_index = len(trace_events)
                    for section in ("model_exchanges", "adapter_events"):
                        items = trace_result.get(section, [])
                        if not isinstance(items, list):
                            continue
                        for item in items:
                            event_type = item.get("type", section) if isinstance(item, dict) else section
                            trace_events.append({
                                "index": next_index,
                                "time_unix_ns": int(time.time_ns()),
                                "type": event_type,
                                "source": section,
                                "event": to_jsonable(item),
                            })
                            next_index += 1
                    trace_capture.update({
                        "task_id": task["_id"],
                        "attempt": run_round,
                        "started_at_unix": time.time() - (res["wall_ms"] / 1000),
                        "events": trace_events,
                    })
                    trace_record = {
                        "framework": fw,
                        "task_id": task["_id"],
                        "attempt": run_round,
                        "row": {k: v for k, v in res.items() if k != "full_answer"},
                        "trace_event_count": len(trace_events)
                        + len(trace_result.get("blackboard_events", []))
                        + len(trace_capture.get("benchmark_tool_events", [])),
                        "trace_capture": trace_capture,
                    }
                    with gzip.open(trace_path, "at", encoding="utf-8") as trace_file:
                        trace_file.write(json.dumps(trace_record, ensure_ascii=False) + "\n")
                    run_metadata["trace_records_written"][fw] += 1
                results.append(res)
                done_keys.add((run_round, task["_id"], fw))
                c_icon = "✅" if res["correct"] else "❌"
                print(f" {c_icon} {res['target']} | tokens={res['total_tokens']:,} | wall={res['wall_ms']:.0f}ms | calls={res['model_calls']}")
                write_report(results, model_name, len(tasks))
                run_metadata["completed_attempts"] = len(results)
                run_metadata["updated_at_unix"] = time.time()
                (RESULTS_DIR / "run_metadata.json").write_text(json.dumps(run_metadata, indent=2), encoding="utf-8")
                await asyncio.sleep(1.5)

    total_time = time.perf_counter() - start_all
    if args.trace:
        run_metadata["trace_complete"] = all(
            run_metadata["trace_records_written"].get(framework, 0)
            == run_metadata["trace_expected_records"].get(framework, 0)
            for framework in args.frameworks
        )
        run_metadata["updated_at_unix"] = time.time()
        (RESULTS_DIR / "run_metadata.json").write_text(json.dumps(run_metadata, indent=2), encoding="utf-8")
    print(f"\n=== Completed {len(results)} runs in {total_time:.1f}s ===")
    print(f"Full report written to {REPORT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
