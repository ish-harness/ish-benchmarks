"""Framework-native agent builder; shared task policy and measurement live in run.py."""

from __future__ import annotations
import sys
from pathlib import Path
from run import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "ish_blackboard"


def _flat_usages(usages: Any) -> list[dict[str, Any]]:
    """Flatten the typed `ModelUsage` fields to the prompt_tokens/completion_tokens/latency_ms shape
    run.py's _record_model_usages reads."""
    flat = []
    for item in usages or []:
        flat.append({
            "prompt_tokens": item.prompt_tokens,
            "completion_tokens": item.completion_tokens,
            "latency_ms": float(item.latency_ms or 0.0),
        })
    return flat


async def _execute_agent(
    workload: str, endpoint: str, key: str, model_name: str, usage: Usage
) -> str:
    from ish import Agent, Context, ModelConfig, ProviderKind

    # Include framework construction and the first call, as comparator frameworks
    # build their execution objects before invoking them.
    tools = _ish_tools(workload, usage)
    model_config = ModelConfig(
        provider=ProviderKind.OPENAI_RESPONSES,
        name=model_name,
        base_url=endpoint,
        api_key=key,
        timeout=REQUEST_TIMEOUT_SECONDS,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        retry_attempts=0,
        **model_request_kwargs(model_name),
    )
    responses = []
    # Successor of 0.1.0 `Context()`: one default context (all context tools, not
    # blackboard_only), shared by every turn, mounted on the agent.
    context = Context()
    try:
        agent = Agent(
            name="benchmark_agent",
            instructions=WORKLOADS[workload]["system"],
            model_config=model_config,
            tools=tools,
            context=context,
            max_turns=MAX_MODEL_CALLS,
        )

        if workload in {"stateful_policy_dialogue", "multi_turn_inventory_action"}:
            history = None
            for turn, prompt in enumerate(WORKLOADS[workload]["turns"], start=1):
                usage.current_turn = turn
                run_options = {} if history is None else {"history": history}
                response = await agent.run_async(prompt, **run_options)
                history = response.history
                responses.append(response)
        else:
            responses.append(await agent.run_async(WORKLOADS[workload]["prompt"]))
    finally:
        context.close()
    response = responses[-1]
    for item in responses:
        usages = getattr(item, "model_usages", []) or []
        usage.calls += len(usages)
        usage.prompt_tokens += int(getattr(item, "prompt_tokens", 0) or 0)
        usage.completion_tokens += int(getattr(item, "completion_tokens", 0) or 0)
        _record_model_usages(usage, _flat_usages(usages), "agent")
    usage.trace_path = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="tool_selection",
        framework=FRAMEWORK, sample_id=workload,
        config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tool_names": [t.name for t in tools]},
        result={"history": to_jsonable(getattr(response, "history", [])),
                "model_usages": to_jsonable(getattr(response, "model_usages", [])),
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
