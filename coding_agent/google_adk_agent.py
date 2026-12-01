"""Framework-specific coding agent builder; shared task and measurement are in run.py."""

from __future__ import annotations
from run import *
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "google_adk"


async def _execute_agent(
    root: Path,
    h: Harness,
    endpoint: str,
    key: str,
    model_name: str,
    usage: dict[str, Any],
) -> str:
    from google.adk.agents import Agent
    from google.adk.integrations.openai import OpenAIResponsesLlm
    from google.adk.runners import InMemoryRunner
    from google.genai import types
    from openai import AsyncOpenAI

    client = AsyncOpenAI(
        api_key=key,
        base_url=endpoint,
        timeout=180.0,
        max_retries=0,
        default_headers={"api-key": key},
    )
    model = OpenAIResponsesLlm(
        model=model_name,
        client=client,
        reasoning={"effort": "medium"},
        store=False,
    )
    original_generate = model.generate_content_async
    model_call_count = 0
    model_exchanges = []

    async def measured_generate(request, stream=False):
        nonlocal model_call_count
        model_call_count += 1
        if model_call_count > MAX_MODEL_CALLS:
            raise RuntimeError(f"Agent exceeded {MAX_MODEL_CALLS} model calls")
        model_started = time.perf_counter()
        exchange = {"request": to_jsonable(request), "responses": []}
        model_exchanges.append(exchange)
        try:
            async for response in original_generate(request, stream=stream):
                exchange["responses"].append(to_jsonable(response))
                yield response
        finally:
            usage["model_latency_ms"] += (time.perf_counter() - model_started) * 1000

    object.__setattr__(model, "generate_content_async", measured_generate)
    agent = Agent(
        name="coding_benchmark",
        model=model,
        instruction=SYSTEM,
        tools=h.functions(),
        generate_content_config=types.GenerateContentConfig(
            max_output_tokens=MAX_OUTPUT_TOKENS
        ),
    )
    events = await InMemoryRunner(
        agent=agent, app_name="ish_coding_benchmark"
    ).run_debug([PROMPT], quiet=True)
    text, calls = ([], 0)
    for event in events:
        meta = getattr(event, "usage_metadata", None)
        if meta:
            calls += 1
            usage["total_tokens"] += int(
                getattr(meta, "prompt_token_count", 0) or 0
            ) + int(getattr(meta, "candidates_token_count", 0) or 0)
        content = getattr(event, "content", None)
        for part in getattr(content, "parts", []) if content else []:
            if getattr(part, "text", None):
                text.append(part.text)
    usage["model_calls"] = calls
    usage["trace_path"] = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="coding_agent", framework=FRAMEWORK,
        sample_id=f"rep-{usage.get('repetition', 0)}",
        config={"model": model_name, "endpoint": endpoint, "system": SYSTEM, "prompt": PROMPT,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tools": [getattr(t, "__name__", str(t)) for t in h.functions()]},
        result={"history": to_jsonable(events), "model_exchanges": model_exchanges,
                "content": "\n".join(text), "tool_calls": h.names},
    )
    return "\n".join(text)


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
