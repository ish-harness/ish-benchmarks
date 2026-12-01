"""Helpers for recording framework interaction traces in LongBench runs."""

from __future__ import annotations

import dataclasses
import inspect
import re
from collections.abc import Mapping
from typing import Any, Callable

_SECRET_KEY = re.compile(r"(api[_-]?key|authorization|access[_-]?token|secret|password)", re.I)


def to_jsonable(value: Any) -> Any:
    """Convert SDK message/event objects to JSON-safe values without failing a run."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if hasattr(value, "model_dump"):
        try:
            return to_jsonable(value.model_dump(mode="json"))
        except (TypeError, ValueError):
            try:
                return to_jsonable(value.model_dump())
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


def shared_tool_contracts(tools: list[Callable[..., Any]]) -> list[dict[str, str]]:
    """Describe the benchmark tools passed into each framework adapter."""
    contracts = []
    for function in tools:
        try:
            signature = str(inspect.signature(function))
        except (TypeError, ValueError):
            signature = ""
        contracts.append({
            "name": getattr(function, "__name__", type(function).__name__),
            "description": inspect.getdoc(function) or "",
            "signature": signature,
        })
    return contracts


def new_trace_capture(
    framework: str,
    prompt: str,
    system_instruction: str,
    model_name: str,
    max_model_calls: int,
    tools: list[Callable[..., Any]],
    *,
    context_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create the common trace envelope; adapters fill in their native history."""
    config: dict[str, Any] = {
        "prompt": prompt,
        "system_instruction": system_instruction,
        "model_name": model_name,
        "max_model_calls": max_model_calls,
        "tool_contracts": shared_tool_contracts(tools),
    }
    if context_data is not None:
        config["context_data"] = context_data
    return {
        "schema_version": 3,
        "framework": framework,
        "config": config,
        "result": {
            "content": "",
            "history": [],
            "model_usages": [],
            "model_exchanges": [],
            "adapter_events": [],
        },
    }
