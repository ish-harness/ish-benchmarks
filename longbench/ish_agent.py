"""Framework-specific LongBench-v2 agent builder for ISH (Baseline), on ish-harness 0.2.1."""

from __future__ import annotations

import inspect
from typing import Any, Callable

from ish import Agent, ModelConfig, ProviderKind, Security, Tool
from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "ish"

_JSON_TYPES = {"str": "string", "int": "integer", "float": "number", "bool": "boolean"}


def _schema(fn: Callable) -> dict[str, Any]:
    """Mirror the schema the 0.1.0 `tool(fn)` helper derived: one property per parameter typed from its
    annotation, all required, docstring as description. Passed as the full JSON Schema form so the bytes
    sent to the model are unchanged."""
    params = inspect.signature(fn).parameters
    schema: dict[str, Any] = {
        "type": "object",
        "properties": {
            name: {"type": _JSON_TYPES[getattr(p.annotation, "__name__", str(p.annotation))]}
            for name, p in params.items()
        },
    }
    if params:
        schema["required"] = list(params)
    return schema


def _ish_tool(fn: Callable) -> Tool:
    return Tool(
        fn.__name__, inspect.getdoc(fn), "",
        lambda arguments, _cancel, fn=fn: fn(**(arguments or {})),
        schema=_schema(fn), read_only=True, mutates=False,
    )


async def execute_task(
    tools_list: list[Callable],
    prompt: str,
    system_instruction: str,
    endpoint: str,
    key: str,
    model_name: str,
    max_model_calls: int,
    usage: dict[str, Any],
) -> str:
    trace_capture = None
    if usage.get("capture_trace_enabled"):
        trace_capture = new_trace_capture(
            FRAMEWORK, prompt, system_instruction, model_name, max_model_calls, tools_list
        )
        usage["trace_capture"] = trace_capture
    result = await Agent(
        name="ish_longbench",
        instructions=system_instruction,
        max_turns=max_model_calls,
        model_config=ModelConfig(
            provider=ProviderKind.OPENAI_RESPONSES,
            name=model_name,
            base_url=endpoint,
            api_key=key,
            reasoning_effort="medium",
            timeout=180.0,
            retry_attempts=3,
            extra_headers={"api-key": key},
            store=False,
        ),
        tools=[_ish_tool(fn) for fn in tools_list],
        # The 0.1.0 Agent defaults, stated explicitly (no compaction, no circuit breaker).
        compaction=False,
        enable_circuit_breaker=False,
    ).run_async(prompt)
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usage["reasoning_tokens"] = int(getattr(result, "reasoning_tokens", 0) or 0)
    model_usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(model_usages)
    usage["model_latency_ms"] = sum(
        float(item.latency_ms or 0.0) for item in model_usages
    )
    content = str(result.content or "")
    if trace_capture is not None:
        trace_capture["result"].update({
            "content": content,
            "history": to_jsonable(getattr(result, "history", None) or []),
            "model_usages": to_jsonable(model_usages),
        })
    return content


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    Security.sanitize("")


_preload_ish_native_library()
