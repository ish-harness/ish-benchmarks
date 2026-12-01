"""Self-contained benchmark runner and adapter."""

from __future__ import annotations

import sys

sys.modules.setdefault("run", sys.modules[__name__])
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))
sys.path.insert(0, str(BENCHMARKS.parent))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "ish"


# --- Model configuration used by the coding benchmark ---
import os
from dotenv import dotenv_values

MODULE_ROOT = Path(__file__).resolve().parent
REASONING_EFFORT = "medium"
MAX_OUTPUT_TOKENS = 1024
MAX_MODEL_CALLS = 8


def load_config():
    values = {}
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
        raise RuntimeError("Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL")
    return endpoint.rstrip("/"), key, model


def model_request_kwargs(model_name):
    return {"reasoning_effort": REASONING_EFFORT}


def model_temperature_kwargs(model_name):
    return {}


def effective_model_settings(model_name):
    return {
        "temperature": None,
        "reasoning_effort": REASONING_EFFORT,
    }


#!/usr/bin/env python3
"""Live, source-verified coding task across ISH, LangChain, DeepAgents, and ADK."""

import asyncio
import json
import hashlib
import importlib
import random
import statistics
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

MODULE_ROOT = Path(__file__).resolve().parent
RESULTS = MODULE_ROOT / "results"
sys.path.insert(0, str(Path(__file__).resolve().parent))

PROMPT = """Fix the bug in pricing.py so apply_discount(price, percent) applies a percentage discount. Reject negative prices and percentages outside 0..100 with ValueError. Inspect the file, make the smallest correct change, and run test_pricing.py. Report what changed and whether the tests passed."""
SYSTEM = "You are a careful software engineering agent. Inspect source before editing. Make a minimal change, run the provided tests, and report only verified results."
INITIAL = "def apply_discount(price, percent):\n    return price - percent\n"
TESTS = """from pricing import apply_discount
assert apply_discount(100, 20) == 80
assert apply_discount(75, 0) == 75
assert apply_discount(80, 100) == 0
for args in [(-1, 20), (10, -1), (10, 101)]:
    try:
        apply_discount(*args)
    except ValueError:
        pass
    else:
        raise AssertionError(f"expected ValueError for {args}")
print("ALL_TESTS_PASSED")
"""


class Harness:
    def __init__(self, root: Path):
        self.root = root
        self.names: list[str] = []
        self.test_passed = False
        self.test_hash = hashlib.sha256(
            (root / "test_pricing.py").read_bytes()
        ).hexdigest()

    def _path(self, name: str) -> Path:
        normalized = str(name).replace("\\", "/")
        while normalized.startswith("./"):
            normalized = normalized[2:]
        if normalized.startswith("/workspace/"):
            normalized = normalized[len("/workspace/") :]
        normalized = normalized.lstrip("/")
        if normalized not in {"pricing.py", "test_pricing.py"}:
            raise ValueError(
                f"Only pricing.py and test_pricing.py are accessible (received {name!r})"
            )
        return self.root / normalized

    def read_file(self, path: str) -> str:
        """Read pricing.py or test_pricing.py in the isolated task workspace."""
        self.names.append("read_file")
        return self._path(path).read_text(encoding="utf-8")

    def edit_file(self, path: str, target: str, replacement: str) -> str:
        """Replace one exact text fragment in pricing.py; tests are immutable."""
        self.names.append("edit_file")
        if path != "pricing.py":
            return "Edit failed: the test file is immutable."
        file = self._path(path)
        contents = file.read_text(encoding="utf-8")
        if not target or target not in contents:
            return "Edit failed: target text not found."
        file.write_text(contents.replace(target, replacement, 1), encoding="utf-8")
        return f"Updated {path}."

    def run_tests(self) -> str:
        """Run the provided test_pricing.py against the current implementation."""
        self.names.append("run_tests")
        if (
            hashlib.sha256((self.root / "test_pricing.py").read_bytes()).hexdigest()
            != self.test_hash
        ):
            return "Tests rejected: provided test file was modified."
        result = subprocess.run(
            [sys.executable, "test_pricing.py"],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.test_passed = (
            result.returncode == 0 and "ALL_TESTS_PASSED" in result.stdout
        )
        return (
            result.stdout + result.stderr
        ).strip() or f"exit code {result.returncode}"

    def verify_final(self) -> tuple[bool, str]:
        """Independently rerun immutable tests after the agent has finished."""
        if (
            hashlib.sha256((self.root / "test_pricing.py").read_bytes()).hexdigest()
            != self.test_hash
        ):
            return False, "Provided test file was modified."
        result = subprocess.run(
            [sys.executable, "test_pricing.py"],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=20,
        )
        return result.returncode == 0 and "ALL_TESTS_PASSED" in result.stdout, (
            result.stdout + result.stderr
        ).strip()

    def functions(self):
        # Keep the common tools distinct from DeepAgents' built-in filesystem
        # tool names, which this category excludes for cross-framework parity.
        def workspace_read_file(path: str) -> str:
            """Read one of the two provided task files."""
            return self.read_file(path)

        def workspace_edit_file(path: str, target: str, replacement: str) -> str:
            """Replace one exact source fragment; the tests stay immutable."""
            return self.edit_file(path, target, replacement)

        def workspace_run_tests() -> str:
            """Run the provided tests in the isolated task workspace."""
            return self.run_tests()

        return [workspace_read_file, workspace_edit_file, workspace_run_tests]


RUNNERS = {
    name: name for name in ("ish", "langchain_react", "deepagents", "google_adk")
}


def _mean_ci(
    values: list[float], seed: int, draws: int = 5000
) -> tuple[float, float]:
    rng = random.Random(seed)
    samples = sorted(
        statistics.mean(rng.choices(values, k=len(values))) for _ in range(draws)
    )
    return samples[int(draws * 0.025)], samples[min(draws - 1, int(draws * 0.975))]


def _render_results(payload: dict[str, Any]) -> str:
    frameworks = list(dict.fromkeys(row["framework"] for row in payload["results"]))
    stats = {}
    for framework in frameworks:
        rows = [row for row in payload["results"] if row["framework"] == framework]
        tokens = [float(row.get("total_tokens", 0)) for row in rows]
        latency = [float(row.get("latency_ms", 0)) for row in rows]
        seed = int(hashlib.sha256(framework.encode()).hexdigest()[:8], 16)
        stats[framework] = {
            "correct": sum(bool(row.get("correct")) for row in rows),
            "runs": len(rows),
            "tokens": statistics.mean(tokens),
            "tokens_ci": _mean_ci(tokens, seed),
            "latency": statistics.mean(latency),
            "latency_ci": _mean_ci(latency, seed + 1),
            "model_latency": statistics.mean(
                [float(row.get("model_latency_ms", 0)) for row in rows]
            ),
            "model_latency_ci": _mean_ci(
                [float(row.get("model_latency_ms", 0)) for row in rows], seed + 2
            ),
            "framework_overhead": statistics.mean(
                [float(row.get("framework_overhead_ms", 0)) for row in rows]
            ),
        }
    eligible = [fw for fw, item in stats.items() if item["correct"] == item["runs"]]
    def winner(metric, ci_key):
        leaders = [
            fw
            for fw in eligible
            if all(
                fw == other or stats[fw][ci_key][1] < stats[other][ci_key][0]
                for other in eligible
            )
        ]
        return leaders[0] if len(leaders) == 1 else None

    rankings = {
        metric: {
            fw: rank
            for rank, fw in enumerate(
                sorted(frameworks, key=lambda name: (stats[name][metric], name)), 1
            )
        }
        for metric in ("tokens", "latency", "model_latency")
    }
    lines = [
        "# Live coding benchmark",
        "",
        f"Model: `{payload['model']}`. Repetitions per framework: {payload['repetitions']}; total runs: {len(payload['results'])}.",
        "Correctness requires the agent to run the provided tests, preserve the immutable test file, and pass an independent post-run execution of those tests.",
        "Winner rule: all repetitions must be correct and a metric's bootstrap 95% mean interval must be strictly below every other correctness-eligible framework's interval. Four repetitions provide an initial comparison, not a broad coding benchmark.",
        "Model latency is summed at each framework adapter boundary. Framework/tool residual is total wall time minus model-call time; it includes tools and scheduling, not only framework CPU work.",
        "",
        "| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework/tool residual ms |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for framework in sorted(frameworks, key=lambda name: (stats[name]["tokens"], name)):
        item = stats[framework]
        tlo, thi = item["tokens_ci"]
        llo, lhi = item["latency_ci"]
        mlo, mhi = item["model_latency_ci"]
        lines.append(
            f"| {framework} | {item['correct']}/{item['runs']} | {item['tokens']:.0f} ({tlo:.0f}–{thi:.0f}) | {rankings['tokens'][framework]} | {item['latency']:.1f} ({llo:.1f}–{lhi:.1f}) | {rankings['latency'][framework]} | {item['model_latency']:.1f} ({mlo:.1f}–{mhi:.1f}) | {rankings['model_latency'][framework]} | {item['framework_overhead']:.1f} |"
        )
    lines.extend(["", "## Winners", ""])
    for metric, ci_key, label in (
        ("tokens", "tokens_ci", "Token efficiency"),
        ("latency", "latency_ci", "End-to-end wall latency"),
        ("model_latency", "model_latency_ci", "Model-call latency"),
    ):
        observed = min(frameworks, key=lambda fw: (stats[fw][metric], fw))
        lines.append(
            f"- {label}: **{winner(metric, ci_key) or 'No clear winner'}** (lowest observed mean: {observed})."
        )
    misses = [r for r in payload["results"] if not r.get("correct")]
    if misses:
        lines.extend(["", "Correctness failures:"])
        lines.extend(
            f"- {r['framework']} run {r['repetition']}: {r.get('error') or r.get('independent_test_output') or 'tests failed'}"
            for r in misses
        )
    return "\n".join(lines) + "\n"


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def _coding_report(rows: list[dict[str, Any]], label: str) -> str:
    return _render_results(
        {
            "model": os.getenv("AZURE_AI_MODEL")
            or os.getenv("OPENAI_MODEL_NAME")
            or "configured model",
            "repetitions": max(
                (
                    int(row.get("repetition", 0))
                    for row in rows
                ),
                default=0,
            ),
            "results": rows,
        }
    )


async def main_async(repetitions: int, frameworks: list[str]) -> dict[str, Any]:
    endpoint, key, model_name = load_config()
    rows = []
    for framework in frameworks:
        for repetition in range(1, repetitions + 1):
            usage: dict[str, Any] = {
                "total_tokens": 0,
                "model_calls": 0,
                "wall_ms": 0,
                "model_latency_ms": 0,
                "repetition": repetition,
            }
            root = Path(tempfile.mkdtemp(prefix="ish-coding-bench-"))
            (root / "pricing.py").write_text(INITIAL, encoding="utf-8")
            (root / "test_pricing.py").write_text(TESTS, encoding="utf-8")
            h = Harness(root)
            try:
                adapter = importlib.import_module(f"{framework}_agent")
                execute_agent = adapter.build_agent(
                    root, h, endpoint, key, model_name, usage
                )
                started = time.perf_counter()
                answer = await execute_agent()
                usage["wall_ms"] = (time.perf_counter() - started) * 1000
                tests_unchanged = (
                    hashlib.sha256(
                        (h.root / "test_pricing.py").read_bytes()
                    ).hexdigest()
                    == h.test_hash
                )
                tests_passed, independent_test_output = h.verify_final()
                passed = (
                    tests_passed
                    and tests_unchanged
                    and "def apply_discount"
                    in (h.root / "pricing.py").read_text(encoding="utf-8")
                )
                row = {
                    "framework": framework,
                    "repetition": repetition,
                    "trace_path": usage.get("trace_path"),
                    "correct": passed,
                    "tests_passed": tests_passed,
                    "agent_ran_tests": h.test_passed,
                    "independent_test_output": independent_test_output,
                    "tool_calls": h.names,
                    "total_tokens": usage["total_tokens"],
                    "model_calls": usage["model_calls"],
                    "latency_ms": round(usage["wall_ms"], 1),
                    "model_latency_ms": round(usage["model_latency_ms"], 1),
                    "framework_overhead_ms": round(
                        max(
                            0,
                            usage["wall_ms"]
                            - min(usage["wall_ms"], usage["model_latency_ms"]),
                        ),
                        1,
                    ),
                    "answer": answer,
                    "final_source": (h.root / "pricing.py").read_text(encoding="utf-8"),
                }
            except Exception as exc:
                trace_path = usage.get("trace_path") or save_attempt_trace(
                    root=BENCHMARKS,
                    suite="coding_agent",
                    framework=framework,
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
                row = {
                    "framework": framework,
                    "repetition": repetition,
                    "trace_path": trace_path,
                    "correct": False,
                    "tests_passed": False,
                    "error": f"{type(exc).__name__}: {exc}",
                    **usage,
                }
            rows.append(row)
            print(
                f"{framework:<18} run={repetition} correct={row['correct']} tests={row['tests_passed']} tokens={row.get('total_tokens', 0)} wall={row.get('latency_ms', 0)}ms model={row.get('model_latency_ms', 0)}ms overhead={row.get('framework_overhead_ms', 0)}ms",
                flush=True,
            )
            shutil.rmtree(root, ignore_errors=True)
    return {
        "benchmark": "live coding task",
        "model": model_name,
        "endpoint_host": endpoint.split("/")[2] if "://" in endpoint else endpoint,
        **effective_model_settings(model_name),
        "requested_temperature": None,
        "repetitions": repetitions,
        "prompt": PROMPT,
        "system": SYSTEM,
        "task_contract": {
            "workspace_files": ["pricing.py", "test_pricing.py"],
            "test_command": "python test_pricing.py",
            "correctness": "provided tests execute successfully against the final source",
        },
        "results": rows,
    }


async def main() -> int:
    repetitions = 4
    frameworks = ["ish", "ish_blackboard", "langchain_react", "deepagents", "google_adk"]
    payload = await main_async(repetitions, frameworks)
    RESULTS.mkdir(parents=True, exist_ok=True)
    _write_json(RESULTS / "live-coding.json", payload)
    report = _coding_report(payload["results"], "all frameworks")
    (RESULTS / "live-coding.md").write_text(report, encoding="utf-8")
    (RESULTS / "COMPARISON.md").write_text(report, encoding="utf-8")
    return 0 if all(row.get("correct") for row in payload["results"]) else 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
