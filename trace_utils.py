"""Shared serialization and durable storage for benchmark attempt traces."""

from __future__ import annotations

import dataclasses
import gzip
import inspect
import json
import re
import uuid
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable


_SECRET_KEY = re.compile(r"(api[_-]?key|authorization|access[_-]?token|secret|password)", re.I)


def to_jsonable(value: Any) -> Any:
    """Convert framework messages, events, and models into JSON-compatible data."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if hasattr(value, "model_dump"):
        for kwargs in ({"mode": "json"}, {}):
            try:
                return to_jsonable(value.model_dump(**kwargs))
            except Exception:
                pass
    if hasattr(value, "dict"):
        try:
            return to_jsonable(value.dict())
        except Exception:
            pass
    if dataclasses.is_dataclass(value):
        return to_jsonable(dataclasses.asdict(value))
    if isinstance(value, Mapping):
        return {
            str(key): ("[REDACTED]" if _SECRET_KEY.search(str(key)) else to_jsonable(item))
            for key, item in value.items()
        }
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    return str(value)


def tool_contracts(tools: list[Callable[..., Any]]) -> list[dict[str, str]]:
    """Capture the shared benchmark tool definitions."""
    contracts = []
    for fn in tools:
        try:
            signature = str(inspect.signature(fn))
        except (TypeError, ValueError):
            signature = ""
        contracts.append({
            "name": getattr(fn, "__name__", type(fn).__name__),
            "description": inspect.getdoc(fn) or "",
            "signature": signature,
        })
    return contracts


def save_attempt_trace(
    *, root: Path, suite: str, framework: str, sample_id: str,
    config: dict[str, Any], result: dict[str, Any],
) -> str:
    """Write one compressed trace to a unique path; never overwrite earlier runs."""
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ") + "-" + uuid.uuid4().hex[:8]
    record = {
        "schema_version": 1,
        "run_id": run_id,
        "suite": suite,
        "framework": framework,
        "sample_id": sample_id,
        "config": to_jsonable(config),
        "result": to_jsonable(result),
    }
    target_dir = root / "results" / "traces" / run_id
    target_dir.mkdir(parents=True, exist_ok=False)
    target = target_dir / f"{framework}-{sample_id}.json.gz"
    with gzip.open(target, "wt", encoding="utf-8") as handle:
        json.dump(record, handle, ensure_ascii=False, separators=(",", ":"))
        handle.write("\n")
    return str(target)


def attach_trace_value(usage: Any, key: str, value: Any) -> None:
    """Attach trace data to either dict-based or object-based usage meters."""
    if isinstance(usage, dict):
        usage[key] = value
    else:
        setattr(usage, key, value)


def trace_value(usage: Any, key: str, default: Any = None) -> Any:
    """Read trace data from either dict-based or object-based usage meters."""
    if isinstance(usage, dict):
        return usage.get(key, default)
    return getattr(usage, key, default)
