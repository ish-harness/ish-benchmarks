"""Framework-specific coding agent builder; shared task and measurement are in run.py."""

from __future__ import annotations
import inspect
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
    from ish import Agent, Context, ModelConfig, ProviderKind, Tool

    # Tools mirror the schemas the 0.1.0 `tool(fn)` helper derived from each
    # function: string parameters, all required, docstring as description.
    # The full JSON Schema form is used so the bytes sent to the model are unchanged.
    def schema_for(fn) -> dict[str, Any]:
        params = [p for p in inspect.signature(fn).parameters]
        schema: dict[str, Any] = {"type": "object", "properties": {p: {"type": "string"} for p in params}}
        if params:
            schema["required"] = params
        return schema

    def tool_spec(fn) -> dict[str, Any]:
        return {"name": fn.__name__, "description": inspect.getdoc(fn), "parameters": schema_for(fn),
                "read_only": True, "mutates": False}

    def ish_tool(fn) -> Tool:
        return Tool(
            fn.__name__, inspect.getdoc(fn), "",
            lambda arguments, _cancel, fn=fn: fn(**(arguments or {})),
            schema=schema_for(fn), read_only=True, mutates=False,
        )

    functions = h.functions()
    # Successor of 0.1.0 `Context()`: a default context (all context tools,
    # not blackboard_only) mounted on the agent.
    agent = Agent(
        name="coding_benchmark",
        model_config=ModelConfig(
            provider=ProviderKind.OPENAI_RESPONSES,
            name=model_name,
            base_url=endpoint,
            api_key=key,
            timeout=180.0,
            retry_attempts=0,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            **model_request_kwargs(model_name),
        ),
        instructions=SYSTEM,
        tools=[ish_tool(fn) for fn in functions],
        context=Context(),
        max_turns=MAX_MODEL_CALLS,
    )
    result = await agent.run_async(PROMPT)
    usage["trace_path"] = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="large_codebase_agent", framework=FRAMEWORK,
        sample_id=f"rep-{usage.get('repetition', 0)}",
        config={"model": model_name, "endpoint": endpoint, "system": SYSTEM, "prompt": PROMPT,
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tool_names": [getattr(fn, "__name__", str(fn)) for fn in functions],
                "blackboard": True},
        result={"history": to_jsonable(getattr(result, "history", [])),
                "model_usages": to_jsonable(getattr(result, "model_usages", [])),
                "content": result.content, "tool_calls": h.names,
                "final_source": (root / "billing.py").read_text(encoding="utf-8")},
    )
    usage["total_tokens"] = int(getattr(result, "total_tokens", 0) or 0)
    usages = getattr(result, "model_usages", []) or []
    usage["model_calls"] = len(usages)
    usage["model_latency_ms"] = sum(
        float(item.latency_ms or 0.0)
        for item in usages
    )
    return result.content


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
