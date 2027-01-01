#!/usr/bin/env python3
"""Shared live runner for the large codebase coding agent benchmark."""

from __future__ import annotations

import asyncio
import hashlib
import importlib
import json
import math
import os
import random
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dotenv import dotenv_values

MODULE_ROOT = Path(__file__).resolve().parent
FIXTURES_DIR = MODULE_ROOT / "fixtures"
RESULTS_DIR = MODULE_ROOT / "results"
sys.path.insert(0, str(MODULE_ROOT))
sys.path.insert(0, str(MODULE_ROOT.parent))
from trace_utils import save_attempt_trace, to_jsonable

PROMPT = (
    "There is a bug in billing.py affecting the volume discount calculations and edge-case boundary thresholds. "
    "Inspect the files in the codebase, run test_billing.py to observe the failure, make the minimal correct change to billing.py, "
    "and re-run test_billing.py until all tests pass. Report what was changed and whether the tests passed."
)
SYSTEM = (
    "You are a careful software engineering agent. Inspect source before editing. "
    "Make a minimal change, run the provided tests, and report only verified results."
)
FILES = ["config.py", "models.py", "storage.py", "billing.py", "test_billing.py"]


REASONING_EFFORT = "medium"
MAX_OUTPUT_TOKENS = 1024
MAX_MODEL_CALLS = 20


def model_request_kwargs(model_name: str) -> dict[str, Any]:
    return {"reasoning_effort": REASONING_EFFORT}


def model_temperature_kwargs(model_name: str) -> dict[str, Any]:
    return {}


def load_config() -> tuple[str, str, str]:
    values: dict[str, Any] = {}
    for p in (MODULE_ROOT / ".env", MODULE_ROOT.parent.parent / ".env"):
        if p.exists():
            values.update(dotenv_values(p))
    endpoint = values.get("AZURE_AI_ENDPOINT") or os.getenv("AZURE_AI_ENDPOINT") or os.getenv("OPENAI_BASE_URL")
    key = values.get("AZURE_AI_KEY") or os.getenv("AZURE_AI_KEY") or os.getenv("OPENAI_API_KEY")
    model = values.get("AZURE_AI_MODEL") or os.getenv("AZURE_AI_MODEL") or os.getenv("OPENAI_MODEL_NAME")
    if not endpoint or not key or not model:
        raise RuntimeError("Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL in .env")
    return endpoint.rstrip("/"), key, model


class Harness:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.names: list[str] = []
        self.test_passed = False
        self.test_hash = hashlib.sha256((root / "test_billing.py").read_bytes()).hexdigest()

    def _path(self, name: str) -> Path:
        normalized = str(name).replace("\\", "/")
        while normalized.startswith("./"):
            normalized = normalized[2:]
        normalized = normalized.lstrip("/")
        if normalized not in FILES:
            raise ValueError(f"Accessible files: {FILES} (received {name!r})")
        return self.root / normalized

    def list_files(self) -> str:
        self.names.append("list_files")
        return "\n".join(FILES)

    def read_file(self, path: str) -> str:
        self.names.append(f"read_file:{path}")
        return self._path(path).read_text(encoding="utf-8")

    def edit_file(self, path: str, target: str, replacement: str) -> str:
        self.names.append(f"edit_file:{path}")
        if path == "test_billing.py":
            return "Edit failed: the test file is immutable."
        file = self._path(path)
        contents = file.read_text(encoding="utf-8")
        if not target or target not in contents:
            return "Edit failed: target text not found in file."
        file.write_text(contents.replace(target, replacement, 1), encoding="utf-8")
        return f"Updated {path}."

    def run_tests(self) -> str:
        self.names.append("run_tests")
        current_hash = hashlib.sha256((self.root / "test_billing.py").read_bytes()).hexdigest()
        if current_hash != self.test_hash:
            return "Tests rejected: test_billing.py was modified."
        cmd = [sys.executable, str(self.root / "test_billing.py")]
        res = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True)
        if res.returncode == 0 and "ALL_BILLING_TESTS_PASSED" in res.stdout:
            self.test_passed = True
            return "ALL_BILLING_TESTS_PASSED"
        out = (res.stdout + "\n" + res.stderr).strip()
        return out or f"Tests failed with exit code {res.returncode}"

    def verify_final(self) -> tuple[bool, str]:
        cmd = [sys.executable, str(self.root / "test_billing.py")]
        res = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True)
        return (res.returncode == 0 and "ALL_BILLING_TESTS_PASSED" in res.stdout), res.stdout + res.stderr

    def functions(self) -> list[Any]:
        def workspace_list_files() -> str:
            """List all files in the task workspace."""
            return self.list_files()

        def workspace_read_file(path: str) -> str:
            """Read a source file in the isolated task workspace."""
            return self.read_file(path)

        def workspace_edit_file(path: str, target: str, replacement: str) -> str:
            """Replace one exact text fragment in a source file; tests are immutable."""
            return self.edit_file(path, target, replacement)

        def workspace_run_tests() -> str:
            """Run test_billing.py against the current implementation in the workspace."""
            return self.run_tests()

        return [workspace_list_files, workspace_read_file, workspace_edit_file, workspace_run_tests]


def bootstrap_ci(values: list[float], iterations: int = 1000) -> tuple[float, float]:
    if not values:
        return 0.0, 0.0
    if len(values) == 1:
        return values[0], values[0]
    rng = random.Random(42)
    means: list[float] = []
    n = len(values)
    for _ in range(iterations):
        sample = [values[rng.randint(0, n - 1)] for _ in range(n)]
        means.append(statistics.mean(sample))
    means.sort()
    return means[int(0.025 * iterations)], means[int(0.975 * iterations)]


async def main_async(repetitions: int = 4, frameworks: list[str] | None = None) -> dict[str, Any]:
    if frameworks is None:
        frameworks = ["ish", "ish_blackboard", "langchain_react", "deepagents", "google_adk"]
    endpoint, key, model_name = load_config()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, Any]] = []

    for repetition in range(1, repetitions + 1):
        print(f"\n--- Repetition {repetition}/{repetitions} ---")
        order = list(frameworks)
        random.Random(repetition * 1000 + 42).shuffle(order)

        for framework in order:
            usage: dict[str, Any] = {
                "total_tokens": 0,
                "model_calls": 0,
                "wall_ms": 0.0,
                "model_latency_ms": 0.0,
                "repetition": repetition,
            }
            td = tempfile.mkdtemp(prefix="large-codebase-")
            root = Path(td)
            for fname in FILES:
                shutil.copy2(FIXTURES_DIR / fname, root / fname)

            h = Harness(root)
            attempt_started = time.perf_counter()
            try:
                adapter = importlib.import_module(f"{framework}_agent")
                execute_agent = adapter.build_agent(root, h, endpoint, key, model_name, usage)
                started = time.perf_counter()
                answer = await execute_agent()
            except Exception as exc:
                wall_ms = (time.perf_counter() - attempt_started) * 1000
                usage.setdefault("wall_ms", wall_ms)
                usage.setdefault(
                    "framework_overhead_ms",
                    max(0.0, wall_ms - usage["model_latency_ms"]),
                )
                trace_path = usage.get("trace_path") or save_attempt_trace(
                    root=MODULE_ROOT, suite="large_codebase_agent", framework=framework,
                    sample_id=f"rep-{repetition}",
                    config={"prompt": PROMPT, "system": SYSTEM, "model": model_name,
                            "reasoning_effort": REASONING_EFFORT,
                            "max_output_tokens": MAX_OUTPUT_TOKENS,
                            "max_model_calls": MAX_MODEL_CALLS},
                    result={"error": f"{type(exc).__name__}: {exc}",
                            "usage": to_jsonable(usage), "tool_calls": to_jsonable(h.names),
                            "workspace_files": {p.name: p.read_text(encoding="utf-8", errors="replace")
                                                for p in root.iterdir() if p.is_file()}},
                )
                rows.append({"framework": framework, "repetition": repetition,
                             "correct": False, "tests_passed": False,
                             "trace_path": trace_path,
                             "latency_ms": usage["wall_ms"],
                             "model_latency_ms": usage["model_latency_ms"],
                             "framework_overhead_ms": usage["framework_overhead_ms"],
                             "total_tokens": usage["total_tokens"],
                             "model_calls": usage["model_calls"],
                             "error": f"{type(exc).__name__}: {exc}", **usage})
                shutil.rmtree(root, ignore_errors=True)
                continue
            wall_ms = (time.perf_counter() - started) * 1000
            usage["wall_ms"] = wall_ms
            usage["framework_overhead_ms"] = max(0.0, wall_ms - usage["model_latency_ms"])

            tests_passed, final_out = h.verify_final()
            tests_unchanged = (
                hashlib.sha256((root / "test_billing.py").read_bytes()).hexdigest() == h.test_hash
            )
            passed = tests_passed and tests_unchanged

            row = {
                "framework": framework,
                "repetition": repetition,
                "trace_path": usage.get("trace_path"),
                "correct": passed,
                "tests_passed": tests_passed,
                "agent_ran_tests": h.test_passed,
                "tool_calls": h.names,
                "total_tokens": usage["total_tokens"],
                "model_calls": usage["model_calls"],
                "latency_ms": wall_ms,
                "model_latency_ms": usage["model_latency_ms"],
                "framework_overhead_ms": usage["framework_overhead_ms"],
                "answer": answer,
                "final_source": (root / "billing.py").read_text(encoding="utf-8"),
            }
            rows.append(row)
            print(
                f"{framework:<16} rep={repetition} correct={passed} "
                f"tokens={usage['total_tokens']:<6} wall={wall_ms:.1f}ms "
                f"model={usage['model_latency_ms']:.1f}ms overhead={usage['framework_overhead_ms']:.1f}ms"
            )
            shutil.rmtree(root, ignore_errors=True)

    payload = {
        "benchmark": "large_codebase_agent",
        "model": model_name,
        "endpoint": endpoint.split("/")[2] if "://" in endpoint else endpoint,
        "repetitions": repetitions,
        "results": rows,
    }
    _write_reports(payload, frameworks)
    return payload


def winner_lines(summary: dict[str, Any], frameworks: list[str]) -> list[str]:
    """A winner needs every run correct and a 95% interval strictly below every other eligible one."""
    eligible = [f for f in frameworks if summary[f]["runs"] and summary[f]["correct_runs"] == summary[f]["runs"]]
    lines = []
    for label, mean, ci in (
        ("Token Efficiency", "mean_tokens", "tokens_ci"),
        ("Wall Latency", "mean_wall_ms", "wall_ci"),
        ("Harness Overhead", "mean_overhead_ms", "overhead_ci"),
    ):
        if not eligible:
            lines.append(f"- **{label} Winner**: **No clear winner**")
            continue
        best = min(eligible, key=lambda f: summary[f][mean])
        clear = all(summary[best][ci][1] < summary[f][ci][0] for f in eligible if f != best)
        lines.append(
            f"- **{label} Winner**: **{best}**" if clear
            else f"- **{label} Winner**: **No clear winner** (lowest observed mean: {best})"
        )
    return lines


def _write_reports(payload: dict[str, Any], frameworks: list[str]) -> None:
    results = payload["results"]
    summary: dict[str, Any] = {}

    for fw in frameworks:
        fw_rows = [r for r in results if r["framework"] == fw]
        runs = len(fw_rows)
        correct_runs = sum(1 for r in fw_rows if r["correct"])
        tokens = [float(r["total_tokens"]) for r in fw_rows]
        walls = [float(r["latency_ms"]) for r in fw_rows]
        models = [float(r["model_latency_ms"]) for r in fw_rows]
        overheads = [float(r["framework_overhead_ms"]) for r in fw_rows]

        summary[fw] = {
            "runs": runs,
            "correct_runs": correct_runs,
            "mean_tokens": statistics.mean(tokens) if tokens else 0,
            "tokens_ci": bootstrap_ci(tokens),
            "mean_wall_ms": statistics.mean(walls) if walls else 0,
            "wall_ci": bootstrap_ci(walls),
            "mean_model_ms": statistics.mean(models) if models else 0,
            "mean_overhead_ms": statistics.mean(overheads) if overheads else 0,
            "overhead_ci": bootstrap_ci(overheads),
        }
        (RESULTS_DIR / f"{fw}.json").write_text(
            json.dumps({"framework": fw, "summary": summary[fw], "results": fw_rows}, indent=2) + "\n",
            encoding="utf-8",
        )

    lines = [
        "# Large Codebase Coding Agent Benchmark",
        "",
        f"Model: `{payload['model']}`. Repetitions per framework: {payload['repetitions']}; Total runs: {len(results)}.",
        "Task: Multi-file repository (5 modules) with domain models, configuration constants, storage, and unit tests.",
        "Experimental Parity: Identical prompt, identical tools, identical model, zero hardcoding, zero asymmetric hints.",
        "",
        "| Framework | Correct | Mean Tokens (95% CI) | Mean Wall ms (95% CI) | Mean Model ms | Framework Overhead ms |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for fw in frameworks:
        s = summary[fw]
        t_ci = f"{s['tokens_ci'][0]:.1f}–{s['tokens_ci'][1]:.1f}"
        w_ci = f"{s['wall_ci'][0]:.1f}–{s['wall_ci'][1]:.1f}"
        lines.append(
            f"| {fw} | {s['correct_runs']}/{s['runs']} | {s['mean_tokens']:.1f} ({t_ci}) | "
            f"{s['mean_wall_ms']:.1f} ({w_ci}) | {s['mean_model_ms']:.1f} | {s['mean_overhead_ms']:.1f} |"
        )
    lines.extend([
        "",
        "## Performance Winners",
        "",
        *winner_lines(summary, frameworks),
        "",
    ])
    comparison_md = "\n".join(lines) + "\n"
    (RESULTS_DIR / "COMPARISON.md").write_text(comparison_md, encoding="utf-8")
    (RESULTS_DIR / "live-coding.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main_async())
