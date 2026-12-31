#!/usr/bin/env python3
"""Regenerate the README summary tables from the committed result files.

No model or network access. Run from anywhere: `python3 update_readme_tables.py`.
Only the Markdown tables are rewritten; the prose around them is left as it is.

🟩 is set only for a winner the data supports: every run of that framework is correct, there are
repeated observations, and its bootstrap 95% mean interval lies strictly below that of every other
all-correct framework. Single-task and single-pass tables carry no mark.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from statistics import mean

from mean_stats import bootstrap_mean_ci

ROOT = Path(__file__).resolve().parent
NAMES = {
    "ish": "ISh", "ish_blackboard": "ISh Blackboard", "langchain_react": "LangChain ReAct",
    "deepagents": "DeepAgents", "google_adk": "Google ADK", "langgraph": "LangGraph",
}
FIVE = ("ish", "ish_blackboard", "langchain_react", "deepagents", "google_adk")
STANDARD_HEADER = "| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |\n|---|---:|---:|---:|"


def load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def clear_winner(rows: dict[str, list[dict]], key: str) -> str | None:
    eligible = {f: r for f, r in rows.items() if len(r) > 1 and all(x["correct"] for x in r)}
    if not eligible:
        return None
    best = min(eligible, key=lambda f: mean(x[key] for x in eligible[f]))
    ci = {f: bootstrap_mean_ci([x[key] for x in r], seed=20261231) for f, r in eligible.items()}
    return best if all(ci[best][1] < ci[f][0] for f in eligible if f != best) else None


def cell(value: float, digits: int, marked: bool) -> str:
    text = f"{value:,.{digits}f}"
    return f"🟩 **{text}**" if marked else text


def standard_table(rows: dict[str, list[dict]], order, digits: int = 1) -> str:
    token_winner = clear_winner(rows, "tokens")
    residual_winner = clear_winner(rows, "residual")
    lines = [STANDARD_HEADER]
    for f in order:
        r = rows[f]
        lines.append(
            f"| {NAMES[f]} | {cell(mean(x['tokens'] for x in r), digits, f == token_winner)} "
            f"| {mean(x['wall'] for x in r):,.{digits}f} "
            f"| {cell(mean(x['residual'] for x in r), digits, f == residual_winner)} |"
        )
    return "\n".join(lines)


def repeated(results: list[dict], wall_key: str, order, workload: str | None = None) -> dict[str, list[dict]]:
    rows = {f: [] for f in order}
    for x in results:
        if workload is not None and x["workload"] != workload:
            continue
        correct = x["correct"] if "correct" in x else x["correctness"]["passed"]
        rows[x["framework"]].append({
            "tokens": x["total_tokens"], "wall": x[wall_key],
            "residual": x["framework_overhead_ms"], "correct": correct,
        })
    return rows


def per_framework(suite: str, order) -> list[dict]:
    return [x for f in order for x in load(f"{suite}/results/{f}.json")["results"]]


def local_runtime() -> str:
    results = load("local_runtime/results/local-runtime.json")["results"]
    rows = {
        f: [{"tokens": 0, "residual": ms, "correct": results[f]["correct_runs"] == len(results[f]["samples_ms"])}
            for ms in results[f]["samples_ms"]]
        for f in ("ish", "ish_blackboard")
    }
    winner = clear_winner(rows, "residual")
    lines = [STANDARD_HEADER]
    for f, r in rows.items():
        value = mean(x["residual"] for x in r)
        lines.append(f"| {NAMES[f]} | — | {value:.4f} | {cell(value, 4, f == winner)} |")
    return "\n".join(lines)


def longbench_pass(run: str) -> dict[str, list[dict]]:
    return {f: load(f"longbench/results/{run}/{f}/results_1rounds.json") for f in FIVE}


def longbench_current() -> str:
    lines = [
        "| Framework | Correct (of 100) | Tasks ending in an error | Mean token usage | Mean wall time (ms) | Mean residual (ms) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for f, r in longbench_pass("parity_021_20261231_traced_100").items():
        lines.append(
            f"| {NAMES[f]} | {sum(x['correct'] for x in r)} | {sum(bool(x['error']) for x in r)} "
            f"| {mean(x['total_tokens'] for x in r):,.2f} | {mean(x['wall_ms'] for x in r):,.2f} "
            f"| {mean(x['overhead_ms'] for x in r):,.2f} |"
        )
    return "\n".join(lines)


OLD_RUNS = ("parity_run_2_20261113_traced_100", "parity_rerun_20261113_traced_100", "parity_run_3_20261113_traced_100")


def longbench_old() -> list[str]:
    runs = [longbench_pass(run) for run in OLD_RUNS]
    pooled = [STANDARD_HEADER]
    by_run = [
        "| Framework | Run 2 wall (ms) | Run 2 residual (ms) | Rerun wall (ms) | Rerun residual (ms) "
        "| Run 3 wall (ms) | Run 3 residual (ms) | Mean wall (ms) | Mean residual (ms) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for f in FIVE:
        all_rows = [x for run in runs for x in run[f]]
        tokens, wall, residual = (mean(x[k] for x in all_rows) for k in ("total_tokens", "wall_ms", "overhead_ms"))
        pooled.append(f"| {NAMES[f]} | {tokens:,.2f} | {wall:,.2f} | {residual:,.2f} |")
        cells = " | ".join(f"{mean(x[k] for x in run[f]):,.2f}" for run in runs for k in ("wall_ms", "overhead_ms"))
        by_run.append(f"| {NAMES[f]} | {cells} | {wall:,.2f} | {residual:,.2f} |")
    return ["\n".join(pooled), "\n".join(by_run)]


def tau2() -> str:
    names = {"ish": "ISh", "ish_blackboard": "ISh Blackboard", "langchain": "LangChain",
             "deepagents": "DeepAgents", "adk": "Google ADK"}
    lines = [STANDARD_HEADER]
    for x in load("tau2_official/results/latest.json")["results"]:
        wall = sum(x["agent_turn_wall_ms"])
        lines.append(
            f"| {names[x['framework']]} | {x['agent_total_tokens']:,} | {wall:,.1f} "
            f"| {wall - sum(x['agent_model_latency_ms']):,.1f} |"
        )
    return "\n".join(lines)


def tables() -> dict[str, list[str]]:
    workflow = ("ish", "ish_blackboard", "google_adk", "langgraph")
    old = longbench_old()
    out = {
        "local_runtime": [local_runtime()],
        "coding_agent": [standard_table(repeated(load("coding_agent/results/live-coding.json")["results"], "latency_ms", FIVE), FIVE)],
        "large_codebase_agent": [standard_table(repeated(load("large_codebase_agent/results/live-coding.json")["results"], "latency_ms", FIVE), FIVE)],
        "independent_tool_fanout": [standard_table(repeated(per_framework("independent_tool_fanout", FIVE), "wall_ms", FIVE), FIVE)],
        "source_grounded_skills": [standard_table(repeated(per_framework("source_grounded_skills", FIVE), "wall_ms", FIVE), FIVE)],
        "tool_selection": [
            standard_table(repeated(per_framework("tool_selection", FIVE), "wall_ms", FIVE, workload), FIVE)
            for workload in ("tool_selection", "irrelevant_tool_typed_argument", "multi_turn_inventory_action")
        ],
        "workflow_engines": [standard_table(repeated(per_framework("workflow_engines", workflow), "wall_ms", workflow), workflow)],
        "longbench": [longbench_current(), old[0]],
        "tau2_official": [tau2()],
    }
    # The per-run breakdown is shown in the suite README only.
    out["longbench/README"] = [*out["longbench"], old[1]]
    return out


TABLE = re.compile(r"(?m)^\|.*(?:\n\|.*)*")


def replace_tables(text: str, new: list[str], where: str) -> str:
    found = len(TABLE.findall(text))
    if found != len(new):
        raise SystemExit(f"{where}: expected {len(new)} table(s), found {found}")
    replacements = iter(new)
    return TABLE.sub(lambda _: next(replacements), text)


def main() -> None:
    generated = tables()
    for suite in [s for s in generated if "/" not in s]:
        path = ROOT / suite / "README.md"
        text = path.read_text(encoding="utf-8")
        head, start, rest = text.partition("<!-- latest-mean-metrics:start -->")
        body, end, tail = rest.partition("<!-- latest-mean-metrics:end -->")
        body = replace_tables(body, generated.get(f"{suite}/README", generated[suite]), str(path))
        path.write_text(head + start + body + end + tail, encoding="utf-8")

    path = ROOT / "README.md"
    sections = re.split(r"(?m)^(?=## )", path.read_text(encoding="utf-8"))
    for index, section in enumerate(sections):
        match = re.match(r"## \[[^\]]*\]\((\w+)/README\.md\)", section)
        if match:
            sections[index] = replace_tables(section, generated[match.group(1)], f"README.md {match.group(1)}")
    path.write_text("".join(sections), encoding="utf-8")


if __name__ == "__main__":
    main()
