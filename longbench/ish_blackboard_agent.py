"""Framework-specific LongBench-v2 agent builder for ISH with Universal Blackboard, on ish-harness 0.2.1."""

from __future__ import annotations

import inspect
from typing import Any, Callable

from ish import Agent, Context, ModelConfig, ProviderKind, Security, Tool
from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "ish_blackboard"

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
    context_data: dict[str, str],
) -> str:
    # Successor of 0.1.0 `ProgressiveContext(initial_data=...)`: a context whose only agent tool is
    # the progressive `blackboard` tool (blackboard_only), mounted on the agent together with the
    # shared-context prompt block.
    context = Context(blackboard_only=True)
    try:
        for data_key, value in context_data.items():
            context.set(data_key, value, author="system")
        result = await Agent(
            name="ish_bb_longbench",
            instructions=system_instruction,
            max_turns=max_model_calls,
            context=context,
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
        stats = context.document_stats("longbench_document")
    finally:
        context.close()
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usage["reasoning_tokens"] = int(getattr(result, "reasoning_tokens", 0) or 0)
    model_usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(model_usages)
    usage["model_latency_ms"] = sum(
        float(item.latency_ms or 0.0) for item in model_usages
    )
    usage["tool_calls"] = int(getattr(result, "tool_calls_count", 0) or 0)
    usage["blackboard_telemetry"] = {
        name: getattr(stats, name)
        for name in (
            "format", "full_read_calls", "full_read_characters", "indexed_passages", "inspect_calls",
            "read_calls", "returned_characters", "search_calls", "search_no_hits", "source_characters",
        )
    }
    content = str(result.content or "")
    usage["completion_reason"] = (
        "empty_final_at_turn_limit" if not content and usage["model_calls"] >= max_model_calls
        else "empty_final" if not content
        else "completed"
    )

    if usage.get("capture_trace_enabled"):
        trace_capture = new_trace_capture(
            FRAMEWORK,
            prompt,
            system_instruction,
            model_name,
            max_model_calls,
            tools_list,
            context_data=context_data,
        )
        trace_capture["config"]["compaction"] = "off (set explicitly)"
        # The blackboard tool's own contract is built inside Rust and is not exposed by the
        # API; only the host tools' contracts are recorded.
        trace_capture["config"]["tool_contracts"] = [
            {"name": fn.__name__, "description": inspect.getdoc(fn), "schema": _schema(fn)}
            for fn in tools_list
        ]
        trace_capture["result"].update({
            "content": content,
            "history": to_jsonable(getattr(result, "history", None) or []),
            "model_usages": to_jsonable(model_usages),
            "completion_reason": usage["completion_reason"],
            "blackboard_telemetry": usage["blackboard_telemetry"],
            "blackboard_events": _blackboard_events(getattr(result, "history", None) or []),
        })
        usage["trace_capture"] = trace_capture
    return content


def _blackboard_events(history: list[Any]) -> list[dict[str, Any]]:
    """Rust runs the blackboard tool, so the host sees no callbacks; rebuild the old `document_events` list
    (tool, input, output) from the run history."""
    # History entries and their tool calls are typed dicts (`ChatMessage`, `ToolCall`).
    def field(item: Any, name: str) -> Any:
        return item.get(name) if isinstance(item, dict) else getattr(item, name, None)

    calls: dict[str, dict[str, Any]] = {}
    events: list[dict[str, Any]] = []
    for message in history:
        for call in field(message, "tool_calls") or []:
            if field(call, "name") == "blackboard":
                calls[field(call, "id") or ""] = {"tool": "blackboard", "input": field(call, "arguments")}
        call_id = field(message, "tool_call_id")
        if field(message, "role") == "tool" and call_id in calls:
            events.append({**calls.pop(call_id), "output": field(message, "content")})
    return to_jsonable(events)


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    Security.sanitize("")


_preload_ish_native_library()
