"""DeepAgents native framework adapter for official τ² tasks."""

from __future__ import annotations

import time

from run import AGENT_TIMEOUT_SECONDS, FrameworkAdapter, MAX_NATIVE_MODEL_CALLS


class Adapter(FrameworkAdapter):
    framework = "deepagents"

    @classmethod
    def factory(cls, tools, domain_policy, llm=None, llm_args=None, **kwargs):
        from tau2.agent.base_agent import HalfDuplexAgent

        class ProtocolAdapter(cls, HalfDuplexAgent):
            def __init__(self):
                HalfDuplexAgent.__init__(self, tools=tools, domain_policy=domain_policy)
                FrameworkAdapter.__init__(self, tools, domain_policy, llm, llm_args, **kwargs)

        return ProtocolAdapter()

    async def invoke_native(self, prompt, functions, cloned_tools):
        from trace_utils import to_jsonable
        from deepagents import create_deep_agent
        from langchain_core.callbacks.base import BaseCallbackHandler
        from langchain_core.tools import StructuredTool
        from langchain_openai import ChatOpenAI

        metrics = {"model_ms": [], "input_tokens": 0, "output_tokens": 0}
        metrics["model_exchanges"] = []
        pending = {}
        call_count = 0

        class Meter(BaseCallbackHandler):
            def __init__(self):
                self.model_name = self_model_name

            def on_chat_model_start(self, serialized, messages, *, run_id, **kwargs):
                nonlocal call_count
                call_count += 1
                if call_count > MAX_NATIVE_MODEL_CALLS:
                    raise RuntimeError(f"Native tool loop exceeded {MAX_NATIVE_MODEL_CALLS} model calls")
                reservation = BUDGET.reserve(len(json_safe(messages).encode()), MAX_OUTPUT_TOKENS)
                metrics["model_exchanges"].append({
                    "run_id": str(run_id),
                    "request": {"messages": to_jsonable(messages),
                                "invocation_params": to_jsonable(kwargs.get("invocation_params", {}))},
                    "responses": [],
                })
                pending[str(run_id)] = (time.perf_counter_ns(), reservation)

            def on_llm_end(self, response, *, run_id, **kwargs):
                exchange = next((item for item in reversed(metrics["model_exchanges"])
                                 if item["run_id"] == str(run_id)), None)
                if exchange is not None:
                    exchange["responses"].append(to_jsonable(response))
                current = pending.pop(str(run_id), None)
                if current is None:
                    return
                started, reservation = current
                elapsed = (time.perf_counter_ns() - started) / 1_000_000
                metrics["model_ms"].append(elapsed)
                prompt_tokens = output_tokens = 0
                for group in response.generations:
                    for generation in group:
                        metadata = getattr(getattr(generation, "message", None), "usage_metadata", None) or {}
                        prompt_tokens += int(metadata.get("input_tokens", 0) or 0)
                        output_tokens += int(metadata.get("output_tokens", 0) or 0)
                metrics["input_tokens"] += prompt_tokens
                metrics["output_tokens"] += output_tokens
                BUDGET.settle(reservation, prompt_tokens, output_tokens, elapsed, "agent", self.model_name)

            def on_llm_error(self, error, *, run_id, **kwargs):
                current = pending.pop(str(run_id), None)
                if current:
                    with BUDGET.lock:
                        BUDGET.reserved -= current[1]

        model = ChatOpenAI(
            model=self.model_name,
            base_url=self.endpoint,
            api_key=self.api_key,
            default_headers={"api-key": self.api_key},
            reasoning={"effort": "medium"},
            use_responses_api=True,
            store=False,
            max_tokens=MAX_OUTPUT_TOKENS,
            max_retries=0,
            timeout=AGENT_TIMEOUT_SECONDS,
        )
        self_model_name = self.model_name
        agent = create_deep_agent(
            model=model,
            tools=[StructuredTool.from_function(fn, name=tool.name, description=tool._get_description(), args_schema=tool.params) for fn, tool in zip(functions, cloned_tools)],
            system_prompt=self.domain_policy,
        )
        # DeepAgents' async transport leaves an HTTP connection cleanup task
        # attached to τ²'s per-task loop in this sync HalfDuplexAgent adapter.
        # Use its supported synchronous invoke path so connection lifecycle is
        # scoped to the same call and does not outlive τ²'s task loop.
        result = agent.invoke(
            {"messages": [("user", prompt)]},
            config={"callbacks": [Meter()], "recursion_limit": MAX_NATIVE_MODEL_CALLS * 2 + 1},
        )
        messages = result.get("messages", [])
        answer = str(getattr(messages[-1], "content", "") or "") if messages else ""
        metrics["history"] = messages
        return answer, metrics


def json_safe(messages):
    import json
    return json.dumps(messages, default=str, ensure_ascii=False)


from run import BUDGET, MAX_OUTPUT_TOKENS
