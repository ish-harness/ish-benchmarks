"""Framework-specific LongBench-v2 agent builder for Google ADK."""

from __future__ import annotations

import time
from typing import Any, Callable

from trace_utils import new_trace_capture, to_jsonable

FRAMEWORK = "google_adk"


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
    from google.adk.agents import Agent
    from google.adk.integrations.openai import OpenAIResponsesLlm
    from google.adk.agents.run_config import RunConfig
    from google.adk.runners import InMemoryRunner
    from openai import AsyncOpenAI

    client = AsyncOpenAI(
        api_key=key,
        base_url=endpoint,
        timeout=180.0,
        max_retries=3,
        default_headers={"api-key": key},
    )
    model = OpenAIResponsesLlm(
        model=model_name,
        client=client,
        reasoning={"effort": "medium"},
        store=False,
    )
    original_generate = model.generate_content_async
    trace_enabled = bool(usage.get("capture_trace_enabled"))
    model_exchanges: list[dict[str, Any]] = []

    async def measured_generate(request: Any, stream: bool = False):
        if usage["model_calls"] >= max_model_calls:
            raise RuntimeError(f"Model call budget of {max_model_calls} exceeded")
        model_started = time.perf_counter()
        usage["model_calls"] += 1
        exchange = {"request": to_jsonable(request), "responses": []}
        if trace_enabled:
            model_exchanges.append(exchange)
        try:
            async for response in original_generate(request, stream=stream):
                if trace_enabled:
                    exchange["responses"].append(to_jsonable(response))
                yield response
        finally:
            usage["model_latency_ms"] += (time.perf_counter() - model_started) * 1000

    object.__setattr__(model, "generate_content_async", measured_generate)
    agent = Agent(
        name="adk_longbench",
        model=model,
        instruction=system_instruction,
        tools=tools_list,
    )
    trace_capture = None
    if trace_enabled:
        trace_capture = new_trace_capture(
            FRAMEWORK, prompt, system_instruction, model_name, max_model_calls, tools_list
        )
        usage["trace_capture"] = trace_capture
    events: list[Any] = []
    final_answer = ""
    try:
        events = await InMemoryRunner(
            agent=agent, app_name="longbench_adk"
        ).run_debug(
            [prompt],
            run_config=RunConfig(max_llm_calls=max_model_calls),
            quiet=True,
        )
        for event in events:
            meta = getattr(event, "usage_metadata", None)
            if meta:
                usage["total_tokens"] += int(
                    getattr(meta, "prompt_token_count", 0) or 0
                ) + int(getattr(meta, "candidates_token_count", 0) or 0)
            if getattr(event, "author", None) != "adk_longbench":
                continue
            is_final_response = getattr(event, "is_final_response", None)
            if not callable(is_final_response) or not is_final_response():
                continue
            content = getattr(event, "content", None)
            event_text: list[str] = []
            for part in getattr(content, "parts", []) if content else []:
                if getattr(part, "text", None):
                    event_text.append(part.text)
            if event_text:
                final_answer = "\n".join(event_text)
    finally:
        if trace_capture is not None:
            trace_capture["result"].update({
                "content": final_answer,
                "history": to_jsonable(events),
                "model_exchanges": to_jsonable(model_exchanges),
            })
    return final_answer
