"""Framework-specific coding agent builder; shared task and measurement are in run.py."""

from __future__ import annotations
from run import *
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "deepagents"


async def _execute_agent(
    root: Path,
    h: Harness,
    endpoint: str,
    key: str,
    model_name: str,
    usage: dict[str, Any],
) -> str:
    from deepagents import create_deep_agent
    from deepagents.backends.filesystem import FilesystemBackend
    from langchain_core.callbacks.base import BaseCallbackHandler
    from langchain_openai import ChatOpenAI
    # Each repetition gets a disposable source workspace and independent tests.

    class Meter(BaseCallbackHandler):
        def __init__(self):
            self.events = []

        def _start(self, **kwargs):
            run_id = str(kwargs.get("run_id", ""))
            seen = getattr(self, "_seen_model_runs", set())
            if run_id and run_id not in seen:
                seen.add(run_id)
                self._seen_model_runs = seen
                count = getattr(self, "_model_call_count", 0) + 1
                self._model_call_count = count
                if count > MAX_MODEL_CALLS:
                    raise RuntimeError(f"Agent exceeded {MAX_MODEL_CALLS} model calls")
            if run_id:
                self.starts = getattr(self, "starts", {})
                self.starts[run_id] = time.perf_counter()

        def on_llm_start(self, serialized, prompts, **kwargs):
            self._start(**kwargs)

        def on_chat_model_start(self, serialized, messages, **kwargs):
            self._start(**kwargs)
            self.events.append({"type": "model_request", "messages": to_jsonable(messages), "invocation_params": to_jsonable(kwargs.get("invocation_params", {}))})

        def on_llm_end(self, response, **kwargs):
            self.events.append({"type": "model_response", "response": to_jsonable(response)})
            start = getattr(self, "starts", {}).pop(str(kwargs.get("run_id", "")), None)
            if start is not None:
                usage["model_latency_ms"] += (time.perf_counter() - start) * 1000
            for batch in response.generations:
                for gen in batch:
                    meta = (
                        getattr(getattr(gen, "message", None), "usage_metadata", None)
                        or {}
                    )
                    usage["total_tokens"] += int(meta.get("input_tokens", 0)) + int(
                        meta.get("output_tokens", 0)
                    )
                    usage["model_calls"] += 1

    model = ChatOpenAI(
        model=model_name,
        base_url=endpoint,
        api_key=key,
        default_headers={"api-key": key},
        use_responses_api=True,
        store=False,
        **model_request_kwargs(model_name),
        max_tokens=MAX_OUTPUT_TOKENS,
        request_timeout=180.0,
        max_retries=0,
    )
    agent = create_deep_agent(
        model=model,
        tools=h.functions(),
        system_prompt=SYSTEM,
        backend=FilesystemBackend(root_dir=root, virtual_mode=True),
    )
    meter = Meter()
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": PROMPT}]},
        config={"callbacks": [meter]},
    )
    usage["trace_path"] = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="coding_agent", framework=FRAMEWORK,
        sample_id=f"rep-{usage.get('repetition', 0)}",
        config={"model": model_name, "endpoint": endpoint, "system": SYSTEM, "prompt": PROMPT,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tools": [getattr(t, "name", str(t)) for t in h.functions()]},
        result={"history": to_jsonable(result.get("messages", [])), "events": meter.events,
                "content": str(getattr(result["messages"][-1], "content", ""))},
    )
    return str(getattr(result["messages"][-1], "content", ""))


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
