"""Framework-native agent builder; shared task policy and measurement live in run.py."""

from __future__ import annotations
import inspect
import sys
from pathlib import Path
from run import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "ish_blackboard"


def _ish_tools(workload: str, usage: Usage):
    from ish import Tool

    read_only = workload in {"tool_selection", "independent_signal_fanout"}
    tools = []
    for name, description, fn in _fixture_functions(workload, usage):
        # Same schema the 0.1.0 tool(fn) derived: string params, all required. The full
        # JSON Schema form keeps the bytes sent to the model unchanged.
        params = list(inspect.signature(fn).parameters)
        schema: dict[str, Any] = {"type": "object", "properties": {p: {"type": "string"} for p in params}}
        if params:
            schema["required"] = params
        # Blocking function: the sync fixture (time.sleep) runs off the event loop
        # so parallel tool calls from one model turn can overlap, as before.
        tools.append(
            Tool(
                name, description, "",
                lambda arguments, _c, fn=fn: fn(**(arguments or {})),
                schema=schema, read_only=read_only, mutates=False,
            )
        )
    return tools


async def _execute_agent(
    workload: str, endpoint: str, key: str, model_name: str, usage: Usage
) -> str:
    from ish import Agent, Context, ModelConfig, ProviderKind

    tools = _ish_tools(workload, usage)
    model_config = ModelConfig(
        provider=ProviderKind.OPENAI_RESPONSES,
        name=model_name,
        base_url=endpoint,
        api_key=key,
        timeout=180.0,
        retry_attempts=0,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        **model_request_kwargs(model_name),
    )
    # Successor of 0.1.0 `Context()`: a default context (all context tools,
    # not blackboard_only) mounted on the agent.
    context = Context()
    try:
        response = await Agent(
            name="benchmark_agent",
            instructions=WORKLOADS[workload]["system"],
            model_config=model_config,
            tools=tools,
            context=context,
            max_turns=MAX_MODEL_CALLS,
        ).run_async(WORKLOADS[workload]["prompt"])
    finally:
        context.close()
    usages = getattr(response, "model_usages", []) or []
    usage.calls += len(usages)
    usage.prompt_tokens += int(getattr(response, "prompt_tokens", 0) or 0)
    usage.completion_tokens += int(getattr(response, "completion_tokens", 0) or 0)
    for item in usages:
        usage.add_model_call(
            "agent",
            item.prompt_tokens,
            item.completion_tokens,
            float(item.latency_ms or 0.0),
        )
    usage.trace_path = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="independent_tool_fanout",
        framework=FRAMEWORK, sample_id=workload,
        config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tools": [t.name for t in tools]},
        result={"history": to_jsonable(getattr(response, "history", [])),
                "model_usages": to_jsonable(usages),
                "content": getattr(response, "content", ""),
                "tool_events": to_jsonable(getattr(usage, "tool_events", []))},
    )
    return _last_text(getattr(response, "content", ""))


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    from ish import Security

    Security.sanitize("")


_preload_ish_native_library()
