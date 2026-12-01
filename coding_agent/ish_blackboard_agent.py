"""Framework-specific coding agent builder; shared task and measurement are in run.py."""

from __future__ import annotations
import sys
from run import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "ish_blackboard"


async def _execute_agent(
    root: Path,
    h: Harness,
    endpoint: str,
    key: str,
    model_name: str,
    usage: dict[str, Any],
) -> str:
    from ish import Agent, tool
    from ish.context import Context
    from ish.integrations.models import OpenAIResponsesModel

    model = OpenAIResponsesModel(
        model=model_name,
        base_url=endpoint,
        api_key=key,
        timeout=180.0,
        retry_attempts=0,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        **model_request_kwargs(model_name),
    )
    agent = Agent(
        name="coding_benchmark",
        instructions=SYSTEM,
        model=model,
        tools=[tool(fn) for fn in h.functions()],
        context=Context(),
        max_turns=MAX_MODEL_CALLS,
    )
    result = await agent.run(PROMPT)
    usage["trace_path"] = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="coding_agent", framework=FRAMEWORK,
        sample_id=f"rep-{usage.get('repetition', 0)}",
        config={"model": model_name, "endpoint": endpoint, "system": SYSTEM, "prompt": PROMPT,
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tool_names": [getattr(fn, "__name__", str(fn)) for fn in h.functions()],
                "blackboard": True},
        result={"history": to_jsonable(getattr(result, "history", [])),
                "model_usages": to_jsonable(getattr(result, "model_usages", [])),
                "content": result.content, "tool_calls": h.names,
                "final_source": (root / "pricing.py").read_text(encoding="utf-8")},
    )
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(usages)
    usage["model_latency_ms"] = sum(
        float(item.get("latency_ms", 0.0) if isinstance(item, dict) else getattr(item, "latency_ms", 0.0) or 0.0)
        for item in usages
    )
    return result.content


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
