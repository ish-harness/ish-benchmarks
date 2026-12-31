#!/usr/bin/env python3
"""Request-capture stub check for the ish and ish blackboard adapters (no real model endpoint).

This script never talks to a real model endpoint and never reads a `.env` file or an API key:

* the adapters are pointed at a local HTTP server started by this script (127.0.0.1, random port);
* the server records the exact request bytes it receives and answers with a canned OpenAI Responses reply
  (first turn: one function call per tool, up to three; every later turn: a final text answer);
* every adapter runs in a child process whose environment is cleaned (no AZURE_*, OPENAI_* or proxy
  variables except the stub values set here), and `dotenv.dotenv_values` / `dotenv.load_dotenv` are
  replaced before any benchmark module is imported, so no `.env` file is opened;
* the child refuses to run unless the endpoint is `http://127.0.0.1:<port>/...`.

Usage (see also the "How to compare" section of the 0.2.0 benchmarks report):

    # record one tree with the SDK installed in the interpreter you run this with
    python stub_request_check.py record --root /path/to/adapters --out /tmp/req-old
    # compare two recordings byte for byte
    python stub_request_check.py compare /tmp/req-old /tmp/req-new

`--root` is a checkout of ish-benchmarks (the directory holding `coding_agent/`, `tool_selection/`, ...).
`--suite-map longbench=<dir>` overrides a suite's directory name relative to `--root` (the 0.1.8 LongBench
adapters live in `longbench_rerun_ish_018_20261217/`).

Not covered: `tau2_official` (needs the tau2 package and its task data; the adapter's request goes through the
same `Agent`/`ModelConfig` code as the other suites) and `local_runtime` requests to a model (it uses a host
model handler, so no HTTP request exists; its recorded host-side model request objects are compared instead).
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import http.server
import importlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
FRAMEWORKS = ("ish", "ish_blackboard")
SUITES = (
    "coding_agent",
    "large_codebase_agent",
    "tool_selection",
    "independent_tool_fanout",
    "source_grounded_skills",
    "workflow_engines",
    "longbench",
    "local_runtime",
)
STUB_KEY = "stub-key"
STUB_MODEL = "stub-model"
FINAL_TEXT = "Stub final answer. The correct answer is (A)."


# --------------------------------------------------------------------------------------------------
# Stub server
# --------------------------------------------------------------------------------------------------

def _fixed_workdir(name: str) -> Path:
    root = Path(tempfile.gettempdir()) / name
    shutil.rmtree(root, ignore_errors=True)
    root.mkdir(parents=True)
    return root


def _sample_arguments(schema: dict[str, Any]) -> dict[str, Any]:
    arguments: dict[str, Any] = {}
    for name, spec in (schema.get("properties") or {}).items():
        spec = spec or {}
        if "enum" in spec:
            arguments[name] = spec["enum"][0]
        elif spec.get("type") == "integer":
            arguments[name] = 1
        elif spec.get("type") == "number":
            arguments[name] = 1.0
        elif spec.get("type") == "boolean":
            arguments[name] = True
        else:
            arguments[name] = "stub"
    return arguments


class _State:
    def __init__(self, out: Path):
        self.out = out
        self.label = "unlabelled"
        self.count = 0
        self.lock = threading.Lock()

    def set_label(self, label: str) -> None:
        with self.lock:
            self.label = label
            self.count = 0

    def record(self, path: str, headers: dict[str, str], body: bytes) -> tuple[int, dict[str, Any] | None]:
        with self.lock:
            self.count += 1
            number = self.count
            target = self.out / self.label
            target.mkdir(parents=True, exist_ok=True)
            (target / f"req-{number:04d}.body").write_bytes(body)
            meta = {"path": path, "headers": {k: v for k, v in sorted(headers.items()) if k != "host"}}
            (target / f"req-{number:04d}.meta.json").write_text(
                json.dumps(meta, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
        try:
            parsed = json.loads(body)
        except ValueError:
            parsed = None
        return number, parsed


def _reply(number: int, request: dict[str, Any] | None) -> dict[str, Any]:
    tools = (request or {}).get("tools") or []
    output: list[dict[str, Any]] = []
    if number == 1 and tools:
        for index, tool in enumerate(tools[:3]):
            output.append({
                "type": "function_call",
                "id": f"fc_{number}_{index}",
                "call_id": f"call_{number}_{index}",
                "name": tool.get("name", ""),
                "arguments": json.dumps(_sample_arguments(tool.get("parameters") or {})),
            })
    else:
        output.append({
            "type": "message", "id": f"msg_{number}", "role": "assistant", "status": "completed",
            "content": [{"type": "output_text", "text": FINAL_TEXT, "annotations": []}],
        })
    return {
        "id": f"resp_{number}", "object": "response", "status": "completed", "model": STUB_MODEL,
        "output": output, "usage": {"input_tokens": 100, "output_tokens": 10, "total_tokens": 110},
    }


def _sse(response: dict[str, Any]) -> bytes:
    events: list[tuple[str, dict[str, Any]]] = []
    for item in response["output"]:
        if item["type"] == "function_call":
            events.append(("response.output_item.added", {"type": "response.output_item.added", "item": {**item, "arguments": ""}}))
            events.append(("response.function_call_arguments.delta", {
                "type": "response.function_call_arguments.delta", "item_id": item["id"], "delta": item["arguments"]}))
        else:
            events.append(("response.output_text.delta", {"type": "response.output_text.delta", "delta": FINAL_TEXT}))
    events.append(("response.completed", {"type": "response.completed", "response": response}))
    return "".join(f"event: {name}\ndata: {json.dumps(data)}\n\n" for name, data in events).encode()


def _make_handler(state: _State):
    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *_args: Any) -> None:  # keep the console quiet
            return

        def do_POST(self) -> None:  # noqa: N802
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length)
            headers = {k.lower(): v for k, v in self.headers.items()}
            number, request = state.record(self.path, headers, body)
            response = _reply(number, request)
            if request and request.get("stream"):
                payload, content_type = _sse(response), "text/event-stream"
            else:
                payload, content_type = json.dumps(response).encode(), "application/json"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    return Handler


# --------------------------------------------------------------------------------------------------
# Child: run one (suite, framework) against the stub
# --------------------------------------------------------------------------------------------------

def _guard_child() -> None:
    import dotenv

    dotenv.dotenv_values = lambda *args, **kwargs: {}
    dotenv.load_dotenv = lambda *args, **kwargs: False
    # Benchmark modules write per-attempt traces next to their sources; the stub check does not need them.
    import trace_utils

    trace_utils.save_attempt_trace = lambda **kwargs: ""


def _import_suite(root: Path, suite_dir: str):
    suite_path = (root / suite_dir).resolve()
    for path in (str(root.resolve()), str(suite_path)):
        if path not in sys.path:
            sys.path.insert(0, path)
    os.chdir(suite_path)
    return suite_path


async def _drive(suite: str, framework: str, endpoint: str, out: Path) -> Any:
    run = importlib.import_module("run")
    key, model = STUB_KEY, STUB_MODEL
    if suite in {"tool_selection", "independent_tool_fanout", "source_grounded_skills"}:
        workloads = getattr(run, "MODULE_WORKLOADS", None) or list(run.WORKLOADS)
        results = []
        for workload in workloads:
            row = await run.run_one(framework, workload, endpoint, key, model)
            results.append({"workload": workload, "error": (row or {}).get("error")})
        return results
    if suite == "coding_agent":
        root = _fixed_workdir("stub-coding-fixed")  # fixed path: the path shows up in tool output, so it must not vary
        (root / "pricing.py").write_text(run.INITIAL, encoding="utf-8")
        (root / "test_pricing.py").write_text(run.TESTS, encoding="utf-8")
        h = run.Harness(root)
        usage: dict[str, Any] = {"total_tokens": 0, "model_calls": 0, "wall_ms": 0, "model_latency_ms": 0, "repetition": 1}
        adapter = importlib.import_module(f"{framework}_agent")
        return await adapter.build_agent(root, h, endpoint, key, model, usage)()
    if suite == "large_codebase_agent":
        root = _fixed_workdir("stub-large-fixed")  # fixed path: the path shows up in tool output, so it must not vary
        for name in run.FILES:
            shutil.copy2(run.FIXTURES_DIR / name, root / name)
        h = run.Harness(root)
        usage = {"total_tokens": 0, "model_calls": 0, "wall_ms": 0.0, "model_latency_ms": 0.0, "repetition": 1}
        adapter = importlib.import_module(f"{framework}_agent")
        return await adapter.build_agent(root, h, endpoint, key, model, usage)()
    if suite == "workflow_engines":
        return await run.run_once(framework, endpoint, key, model, 1)
    if suite == "longbench":
        task = {
            "_id": "stub-task",
            "context": "\n".join(f"Line {i}: the stub document mentions item {i}." for i in range(1, 41)),
            "question": "Which item is mentioned on line 7?",
            "choice_A": "item 7", "choice_B": "item 8", "choice_C": "item 9", "choice_D": "item 10",
            "answer": "A",
        }
        return await run.run_task_framework(task, framework, endpoint, key, model)
    if suite == "local_runtime":
        sys.path.insert(0, str(Path(run.__file__).parent))
        row = await run.measure_once(framework)
        target = out / f"{suite}-{framework}"
        target.mkdir(parents=True, exist_ok=True)
        (target / "model_requests.json").write_text(
            json.dumps({"model_requests": row["model_requests"], "model_responses": row["model_responses"]},
                       indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return {"correct": row["correct"]}
    raise SystemExit(f"unknown suite {suite}")


def child_main(args: argparse.Namespace) -> int:
    if not args.endpoint.startswith("http://127.0.0.1:"):
        raise SystemExit(f"refusing to run: endpoint {args.endpoint!r} is not the local stub")
    _import_suite(Path(args.root), args.suite_dir)
    _guard_child()
    try:
        result = asyncio.run(_drive(args.suite, args.framework, args.endpoint, Path(args.out)))
        print(f"OK {args.suite}/{args.framework}: {str(result)[:300]}")
        return 0
    except BaseException as exc:  # noqa: BLE001 - report and continue with the next suite
        import traceback

        traceback.print_exc()
        print(f"FAILED {args.suite}/{args.framework}: {type(exc).__name__}: {exc}")
        return 1


# --------------------------------------------------------------------------------------------------
# Parent: record
# --------------------------------------------------------------------------------------------------

def record(args: argparse.Namespace) -> int:
    out = Path(args.out).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty; choose a new output directory")
    out.mkdir(parents=True, exist_ok=True)
    suite_map = dict(item.split("=", 1) for item in args.suite_map or [])
    state = _State(out)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _make_handler(state))
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    endpoint = f"http://127.0.0.1:{port}/v1"

    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("AZURE_", "OPENAI_", "HTTP_PROXY", "HTTPS_PROXY",
                                "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"))
           and not any(word in k.upper() for word in ("KEY", "TOKEN", "SECRET"))}
    env.update({
        "AZURE_AI_ENDPOINT": endpoint, "AZURE_AI_KEY": STUB_KEY, "AZURE_AI_MODEL": STUB_MODEL,
        "OPENAI_BASE_URL": endpoint, "OPENAI_API_KEY": STUB_KEY, "OPENAI_MODEL_NAME": STUB_MODEL,
        "NO_PROXY": "*", "no_proxy": "*", "PYTHONDONTWRITEBYTECODE": "1",
    })
    failures = 0
    for suite in args.suites or SUITES:
        suite_dir = suite_map.get(suite, suite)
        for framework in args.frameworks:
            label = f"{suite}-{framework}"
            state.set_label(label)
            cmd = [sys.executable, str(Path(__file__).resolve()), "child", "--root", args.root,
                   "--suite", suite, "--suite-dir", suite_dir, "--framework", framework,
                   "--endpoint", endpoint, "--out", str(out)]
            done = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=args.timeout)
            log = (done.stdout + done.stderr)[-4000:]
            (out / f"{label}.log").write_text(log, encoding="utf-8")
            print(f"{label}: exit {done.returncode}, {state.count} request(s)")
            failures += done.returncode != 0
    server.shutdown()
    print(f"recorded under {out}; {failures} child failure(s) (see <label>.log)")
    return 1 if failures else 0


# --------------------------------------------------------------------------------------------------
# Compare
# --------------------------------------------------------------------------------------------------

def _first_difference(a: bytes, b: bytes) -> str:
    for index, (x, y) in enumerate(zip(a, b)):
        if x != y:
            lo = max(0, index - 60)
            return f"first difference at byte {index}: old ...{a[lo:index + 60]!r}... new ...{b[lo:index + 60]!r}..."
    return f"one body is a prefix of the other (old {len(a)} bytes, new {len(b)} bytes)"


def _drop_nulls(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: _drop_nulls(v) for k, v in value.items() if v is not None}
    if isinstance(value, list):
        return [_drop_nulls(v) for v in value]
    return value


def compare(args: argparse.Namespace) -> int:
    old, new = Path(args.old), Path(args.new)
    ignore = {name.lower() for name in args.ignore_header or []} | {"host"}
    labels = sorted({p.name for p in old.iterdir() if p.is_dir()} | {p.name for p in new.iterdir() if p.is_dir()})
    problems = 0
    for label in labels:
        a, b = old / label, new / label
        if not a.is_dir() or not b.is_dir():
            print(f"DIFF {label}: present only in {'old' if a.is_dir() else 'new'}")
            problems += 1
            continue
        names = sorted({p.name for p in a.iterdir()} | {p.name for p in b.iterdir()})
        same = True
        for name in names:
            pa, pb = a / name, b / name
            if not pa.exists() or not pb.exists():
                print(f"DIFF {label}/{name}: present only in {'old' if pa.exists() else 'new'}")
                same = False
                continue
            if name.endswith(".meta.json"):
                ma, mb = json.loads(pa.read_text()), json.loads(pb.read_text())
                for side in (ma, mb):
                    side["headers"] = {k: v for k, v in side["headers"].items() if k not in ignore}
                if ma != mb:
                    print(f"DIFF {label}/{name}: request path or headers differ\n  old {ma}\n  new {mb}")
                    same = False
            elif name == "model_requests.json":
                # local_runtime: the host-side request objects. 0.1.8 dumped typed message objects with every
                # member (null when unset); later releases hand plain dicts without the unset ones. Compare the content.
                if _drop_nulls(json.loads(pa.read_text())) != _drop_nulls(json.loads(pb.read_text())):
                    print(f"DIFF {label}/{name}: host model requests differ (null members ignored)")
                    same = False
            else:
                da, db = pa.read_bytes(), pb.read_bytes()
                if da != db:
                    print(f"DIFF {label}/{name}: sha256 old {hashlib.sha256(da).hexdigest()[:16]} "
                          f"new {hashlib.sha256(db).hexdigest()[:16]}; {_first_difference(da, db)}")
                    same = False
        print(f"{'SAME' if same else 'DIFF'} {label} ({len([n for n in names if n.endswith('.body')])} request bodies)")
        problems += not same
    print("all recorded requests are byte-identical" if not problems else f"{problems} label(s) differ")
    return 1 if problems else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    rec = sub.add_parser("record", help="run the adapters against the local stub and record request bytes")
    rec.add_argument("--root", required=True, help="ish-benchmarks checkout holding the adapters")
    rec.add_argument("--out", required=True, help="new, empty output directory")
    rec.add_argument("--suites", nargs="*", choices=SUITES)
    rec.add_argument("--frameworks", nargs="*", default=list(FRAMEWORKS))
    rec.add_argument("--suite-map", nargs="*", help="suite=directory overrides, e.g. longbench=longbench_rerun_ish_018_20261217")
    rec.add_argument("--timeout", type=int, default=600)
    cmp_ = sub.add_parser("compare", help="compare two recordings byte for byte")
    cmp_.add_argument("old")
    cmp_.add_argument("new")
    cmp_.add_argument("--ignore-header", nargs="*", help="header names to leave out of the comparison (host is always ignored)")
    child = sub.add_parser("child")
    for flag in ("--root", "--suite", "--suite-dir", "--framework", "--endpoint", "--out"):
        child.add_argument(flag, required=True)
    args = parser.parse_args()
    return {"record": record, "compare": compare, "child": child_main}[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
