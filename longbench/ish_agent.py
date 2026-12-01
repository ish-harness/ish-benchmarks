"""Framework-specific LongBench-v2 agent builder for ISH (Baseline)."""

from __future__ import annotations

from typing import Any, Callable

from ish import Agent, tool
from ish.integrations.models import OpenAIResponsesModel
from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "ish"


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
    model = OpenAIResponsesModel(
        model=model_name,
        base_url=endpoint,
        api_key=key,
        reasoning_effort="medium",
        timeout=180.0,
        retry_attempts=3,
        extra_headers={"api-key": key},
    )

    agent = Agent(
        name="ish_longbench",
        instructions=system_instruction,
        model=model,
        tools=[tool(fn) for fn in tools_list],
        max_turns=max_model_calls,
    )
    trace_capture = None
    if usage.get("capture_trace_enabled"):
        trace_capture = new_trace_capture(
            FRAMEWORK, prompt, system_instruction, model_name, max_model_calls, tools_list
        )
        usage["trace_capture"] = trace_capture
    result = await agent.run(prompt)
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usage["reasoning_tokens"] = int(getattr(result, "reasoning_tokens", 0) or 0)
    model_usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(model_usages)
    usage["model_latency_ms"] = sum(float(item.get("latency_ms", 0.0) or 0.0) for item in model_usages)
    content = str(result.content or "")
    if trace_capture is not None:
        trace_capture["result"].update({
            "content": content,
            "history": to_jsonable(getattr(result, "history", None) or []),
            "model_usages": to_jsonable(model_usages),
        })
    return content
