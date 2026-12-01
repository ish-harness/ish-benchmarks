"""Framework-specific LongBench-v2 agent builder for LangChain ReAct."""

from __future__ import annotations

import time
from typing import Any, Callable

from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "langchain_react"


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
    from langchain.agents import create_agent
    from langchain_core.callbacks.base import BaseCallbackHandler
    from langchain_core.tools import StructuredTool
    from langchain_openai import ChatOpenAI

    trace_enabled = bool(usage.get("capture_trace_enabled"))

    class Meter(BaseCallbackHandler):
        raise_error = True

        def __init__(self) -> None:
            self.events: list[dict[str, Any]] = []

        def _start(self, **kwargs: Any) -> None:
            if usage["model_calls"] >= max_model_calls:
                raise RuntimeError(f"Model call budget of {max_model_calls} exceeded")
            run_id = str(kwargs.get("run_id", ""))
            if run_id:
                self.starts = getattr(self, "starts", {})
                self.starts[run_id] = time.perf_counter()
                usage["model_calls"] += 1

        def _finish(self, run_id: str) -> None:
            start = getattr(self, "starts", {}).pop(run_id, None)
            if start is not None:
                usage["model_latency_ms"] += (time.perf_counter() - start) * 1000

        def on_llm_start(self, serialized: Any, prompts: list[str], **kwargs: Any) -> None:
            self._start(prompts=prompts, **kwargs)

        def on_chat_model_start(self, serialized: Any, messages: list[Any], **kwargs: Any) -> None:
            self._start(messages=messages, **kwargs)
            if trace_enabled:
                self.events.append({
                    "type": "model_request",
                    "run_id": str(kwargs.get("run_id", "")),
                    "messages": to_jsonable(messages),
                    "invocation_params": to_jsonable(kwargs.get("invocation_params", {})),
                    "serialized_model": to_jsonable(serialized),
                })

        def on_llm_end(self, response: Any, **kwargs: Any) -> None:
            run_id = str(kwargs.get("run_id", ""))
            self._finish(run_id)
            if trace_enabled:
                self.events.append({
                    "type": "model_response",
                    "run_id": run_id,
                    "response": to_jsonable(response),
                })
            for batch in response.generations:
                for gen in batch:
                    meta = getattr(getattr(gen, "message", None), "usage_metadata", None) or {}
                    usage["total_tokens"] += int(meta.get("input_tokens", 0)) + int(meta.get("output_tokens", 0))

        def on_llm_error(self, error: BaseException, **kwargs: Any) -> None:
            run_id = str(kwargs.get("run_id", ""))
            self._finish(run_id)
            if trace_enabled:
                self.events.append({"type": "model_error", "run_id": run_id, "error": str(error)})

        def on_tool_start(self, serialized: dict[str, Any], input_str: str, **kwargs: Any) -> None:
            if trace_enabled:
                self.events.append({
                    "type": "tool_start",
                    "run_id": str(kwargs.get("run_id", "")),
                    "name": serialized.get("name") or kwargs.get("name"),
                    "input": input_str,
                })

        def on_tool_end(self, output: Any, **kwargs: Any) -> None:
            if trace_enabled:
                self.events.append({
                    "type": "tool_end",
                    "run_id": str(kwargs.get("run_id", "")),
                    "output": to_jsonable(output),
                })

        def on_tool_error(self, error: BaseException, **kwargs: Any) -> None:
            if trace_enabled:
                self.events.append({
                    "type": "tool_error",
                    "run_id": str(kwargs.get("run_id", "")),
                    "error": str(error),
                })

    model = ChatOpenAI(
        model=model_name,
        base_url=endpoint,
        api_key=key,
        default_headers={"api-key": key},
        reasoning={"effort": "medium"},
        use_responses_api=True,
        store=False,
        request_timeout=180.0,
        max_retries=3,
    )
    tools = [StructuredTool.from_function(f) for f in tools_list]
    agent = create_agent(model=model, tools=tools, system_prompt=system_instruction)
    meter = Meter()
    trace_capture = None
    if trace_enabled:
        trace_capture = new_trace_capture(
            FRAMEWORK, prompt, system_instruction, model_name, max_model_calls, tools_list
        )
        usage["trace_capture"] = trace_capture
    result: Any = None
    try:
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": prompt}]},
            config={
                "callbacks": [meter],
                # This is a graph-step guard only; the callback enforces the shared
                # provider-call budget without limiting native tool sequences.
                "recursion_limit": max(1000, 20 * max_model_calls),
            },
        )
    finally:
        messages = result.get("messages", []) if isinstance(result, dict) else []
        if trace_capture is not None:
            trace_capture["result"].update({
                "content": str(getattr(messages[-1], "content", "")) if messages else "",
                "history": to_jsonable(messages),
                "adapter_events": to_jsonable(meter.events),
            })
    messages = result.get("messages", [])
    return str(getattr(messages[-1], "content", "")) if messages else ""
