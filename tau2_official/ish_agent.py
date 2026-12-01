"""ISH Agent adapter for the official τ² half-duplex agent contract."""

from __future__ import annotations

import json

from run import (
    AGENT_TIMEOUT_SECONDS,
    BUDGET,
    CURRENT_ROLE,
    FrameworkAdapter,
    MAX_NATIVE_MODEL_CALLS,
    MAX_OUTPUT_TOKENS,
)


class Adapter(FrameworkAdapter):
    framework = "ish"

    @classmethod
    def factory(cls, tools, domain_policy, llm=None, llm_args=None, **kwargs):
        from tau2.agent.base_agent import HalfDuplexAgent

        class ProtocolAdapter(cls, HalfDuplexAgent):
            def __init__(self):
                HalfDuplexAgent.__init__(self, tools=tools, domain_policy=domain_policy)
                FrameworkAdapter.__init__(self, tools, domain_policy, llm, llm_args, **kwargs)

        return ProtocolAdapter()

    async def invoke_native(self, prompt, functions, cloned_tools):
        from ish import Agent, tool
        from ish.integrations.models import OpenAIResponsesModel

        wrapped = []
        for fn, tau_tool in zip(functions, cloned_tools):
            ish_tool = tool(name=tau_tool.name, description=tau_tool._get_description())(fn)
            ish_tool.parameters_schema = tau_tool.params.model_json_schema()
            wrapped.append(ish_tool)

        model = OpenAIResponsesModel(
            model=self.model_name,
            base_url=self.endpoint,
            api_key=self.api_key,
            reasoning_effort="medium",
            timeout=AGENT_TIMEOUT_SECONDS,
            retry_attempts=0,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            prompt_cost_per_million_tokens=0.20,
            completion_cost_per_million_tokens=1.20,
            cost_rate_provenance={
                "source": "benchmark estimate",
                "revision": "<BENCHMARK_MODEL>-estimate-2026-11-06",
                "expires_at_unix": 4102444800.0,
            },
        )
        # One official user turn may require multiple framework-native tool/model
        # rounds. ISH executes only cloned τ² tools; the official orchestrator
        # replays captured calls against its own authoritative environment.
        agent = Agent(
            name="ish_tau2_agent",
            model=model,
            instructions=self.domain_policy,
            tools=wrapped,
            max_turns=MAX_NATIVE_MODEL_CALLS,
            cost_rate_provenance={
                "source": "benchmark estimate",
                "revision": "<BENCHMARK_MODEL>-estimate-2026-11-06",
                "expires_at_unix": 4102444800.0,
            },
        )
        # All adapters share the same 12 model-call limit and output cap. The
        # suite-level budget is the only spend cap. Reserve a bounded estimate
        # for the native Rust call before it starts; actual usage is settled
        # from AgentResult.model_usages after Rust returns.
        schemas = [
            {
                "name": tau_tool.name,
                "description": tau_tool._get_description(),
                "parameters": tau_tool.params.model_json_schema(),
            }
            for tau_tool in cloned_tools
        ]
        request_bound_bytes = len(
            json.dumps(
                {
                    "system": self.domain_policy,
                    "prompt": prompt,
                    "tools": schemas,
                },
                default=str,
                ensure_ascii=False,
            ).encode("utf-8")
        )
        # Bound each of the shared maximum 12 requests by the current transcript
        # and full τ² tool catalog, including per-request provider framing.
        aggregate_input_bytes = max(
            0,
            (request_bound_bytes + 4096) * MAX_NATIVE_MODEL_CALLS - 4096,
        )
        reservation = BUDGET.reserve(
            aggregate_input_bytes,
            MAX_OUTPUT_TOKENS * MAX_NATIVE_MODEL_CALLS,
        )
        try:
            result = await agent.run(prompt)
        except BaseException:
            with BUDGET.lock:
                BUDGET.reserved -= reservation
            raise

        raw_usages = list(getattr(result, "model_usages", []) or [])
        usages = []
        for item in raw_usages:
            usage = item if isinstance(item, dict) else vars(item)
            usages.append(
                {
                    "prompt_tokens": int(
                        usage.get("prompt_tokens", usage.get("input_tokens", 0)) or 0
                    ),
                    "completion_tokens": int(
                        usage.get("completion_tokens", usage.get("output_tokens", 0)) or 0
                    ),
                    "latency_ms": float(
                        usage.get("latency_ms", usage.get("duration_ms", 0.0)) or 0.0
                    ),
                    "model": usage.get("model") or self.model_name,
                }
            )
        if not usages:
            # Keep the shared spend cap effective if a backend omits per-call
            # usage; preserve aggregate tokens but mark model latency unavailable.
            usages = [
                {
                    "prompt_tokens": int(getattr(result, "prompt_tokens", 0) or 0),
                    "completion_tokens": int(getattr(result, "completion_tokens", 0) or 0),
                    "latency_ms": 0.0,
                    "model": self.model_name,
                }
            ]
        BUDGET.settle_many(
            reservation, usages, CURRENT_ROLE.get(), self.model_name
        )
        metrics = {
            "model_ms": [usage["latency_ms"] for usage in usages if usage["latency_ms"]],
            "input_tokens": sum(usage["prompt_tokens"] for usage in usages),
            "output_tokens": sum(usage["completion_tokens"] for usage in usages),
            "history": getattr(result, "history", []),
            "model_usages": raw_usages,
            "tool_schemas": schemas,
            "tool_calls": getattr(result, "tool_calls", []),
        }
        return str(getattr(result, "content", "") or ""), metrics
