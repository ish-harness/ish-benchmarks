"""Framework-specific LongBench-v2 agent builder for ISH with Universal Blackboard."""

from __future__ import annotations

import json
from typing import Any, Callable

from ish import Agent, tool
from ish.context import ProgressiveContext
from ish.integrations.models import OpenAIResponsesModel
from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "ish_blackboard"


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
    context = ProgressiveContext(initial_data=context_data)
    context.document_events = []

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
        name="ish_bb_longbench",
        instructions=system_instruction,
        model=model,
        tools=[tool(fn) for fn in tools_list],
        context=context,
        max_turns=max_model_calls,
    )
    result = await agent.run(prompt)
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usage["reasoning_tokens"] = int(getattr(result, "reasoning_tokens", 0) or 0)
    model_usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(model_usages)
    usage["model_latency_ms"] = sum(float(item.get("latency_ms", 0.0) or 0.0) for item in model_usages)
    usage["tool_calls"] = int(getattr(result, "tool_calls_count", 0) or 0)
    usage["blackboard_telemetry"] = json.loads(context.document_stats("longbench_document"))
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
        trace_capture["config"]["context_compaction"] = "off (SDK default)"
        trace_capture["config"]["tool_contracts"] = [
            {
                "name": primitive.name,
                "description": primitive.description,
                "schema": primitive.parameters_schema,
            }
            for primitive in agent.primitives.values()
        ]
        trace_capture["result"].update({
            "content": content,
            "history": to_jsonable(getattr(result, "history", None) or []),
            "model_usages": to_jsonable(model_usages),
            "completion_reason": usage["completion_reason"],
            "blackboard_telemetry": usage["blackboard_telemetry"],
            "blackboard_events": to_jsonable(context.document_events),
        })
        usage["trace_capture"] = trace_capture
    return content
