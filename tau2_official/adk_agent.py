"""Google ADK native agent adapter for official τ² tasks."""

from __future__ import annotations

import json
import time

from run import AGENT_TIMEOUT_SECONDS, FrameworkAdapter, MAX_NATIVE_MODEL_CALLS


class Adapter(FrameworkAdapter):
    framework = "adk"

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
        from google.adk.agents import Agent
        from google.adk.integrations.openai import OpenAIResponsesLlm
        from google.adk.runners import InMemoryRunner
        from google.genai import types
        from openai import AsyncOpenAI

        client = AsyncOpenAI(
            api_key=self.api_key,
            base_url=self.endpoint,
            timeout=AGENT_TIMEOUT_SECONDS,
            max_retries=0,
            default_headers={"api-key": self.api_key},
        )
        model = OpenAIResponsesLlm(
            model=self.model_name,
            client=client,
            reasoning={"effort": "medium"},
            store=False,
        )
        metrics = {"model_ms": [], "input_tokens": 0, "output_tokens": 0}
        metrics["model_exchanges"] = []
        original = model.generate_content_async
        call_count = 0

        async def measured(request, stream=False):
            nonlocal call_count
            call_count += 1
            if call_count > MAX_NATIVE_MODEL_CALLS:
                raise RuntimeError(f"Native tool loop exceeded {MAX_NATIVE_MODEL_CALLS} model calls")
            started = time.perf_counter_ns()
            exchange = {"request": to_jsonable(request), "responses": []}
            metrics["model_exchanges"].append(exchange)
            # Same preflight spend cap and accounting as the other adapters.
            serialized = json.dumps(exchange["request"], default=str, ensure_ascii=False)
            reservation = BUDGET.reserve(len(serialized.encode("utf-8")), MAX_OUTPUT_TOKENS)
            usage = None
            try:
                async for response in original(request, stream=stream):
                    usage = getattr(response, "usage_metadata", None) or usage
                    exchange["responses"].append(to_jsonable(response))
                    yield response
            finally:
                elapsed = (time.perf_counter_ns() - started) / 1_000_000
                metrics["model_ms"].append(elapsed)
                if usage is None:
                    with BUDGET.lock:
                        BUDGET.reserved -= reservation
                else:
                    BUDGET.settle(
                        reservation,
                        int(usage.prompt_token_count or 0),
                        int(usage.candidates_token_count or 0),
                        elapsed, "agent", self.model_name,
                    )

        object.__setattr__(model, "generate_content_async", measured)
        agent = Agent(
            name="tau2_official_adk",
            model=model,
            instruction=self.domain_policy,
            tools=functions,
            generate_content_config=types.GenerateContentConfig(max_output_tokens=MAX_OUTPUT_TOKENS),
        )
        app_name = "tau2_official_benchmark"
        user_id = "tau2_benchmark_user"
        runner = InMemoryRunner(agent=agent, app_name=app_name)
        session = await runner.session_service.create_session(
            app_name=app_name,
            user_id=user_id,
        )
        text_parts = []
        events = []
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session.id,
            new_message=types.Content(
                role="user",
                parts=[types.Part(text=prompt)],
            ),
        ):
            events.append(event)
            usage = getattr(event, "usage_metadata", None)
            metrics["input_tokens"] += int(
                getattr(usage, "prompt_token_count", 0) or 0
            )
            metrics["output_tokens"] += int(
                getattr(usage, "candidates_token_count", 0) or 0
            )
            for part in getattr(getattr(event, "content", None), "parts", []) or []:
                if getattr(part, "text", None):
                    text_parts.append(part.text)
        metrics["history"] = events
        return (text_parts[-1] if text_parts else ""), metrics


from run import BUDGET, MAX_OUTPUT_TOKENS
