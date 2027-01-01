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
        from tau2.environment.environment import Environment
        from ish import Agent, ModelConfig, ProviderKind, Tool
        from ish.types import CostRateProvenance

        # 0.1.0 `tool(name=, description=)(fn)` + parameters_schema override: the
        # official τ² pydantic schema, description from the τ² tool, read_only=True,
        # mutates=False (the 0.1.0 defaults). The schema is passed as the full JSON Schema.
        def ish_tool(fn, tau_tool) -> Tool:
            def call(arguments, _cancel, fn=fn):
                result = fn(**(arguments or {}))
                return result if isinstance(result, str) else Environment.to_json_str(result)

            return Tool(
                tau_tool.name,
                tau_tool._get_description(),
                "",
                call,
                schema=tau_tool.params.model_json_schema(),
                read_only=True,
                mutates=False,
            )

        wrapped = [ish_tool(fn, tau_tool) for fn, tau_tool in zip(functions, cloned_tools)]

        provenance = CostRateProvenance(
            source="benchmark estimate",
            revision="<BENCHMARK_MODEL>-estimate-2026-11-06",
            expires_at_unix=4102444800.0,
        )
        model = ModelConfig(
            provider=ProviderKind.OPENAI_RESPONSES,
            name=self.model_name,
            base_url=self.endpoint,
            api_key=self.api_key,
            reasoning_effort="medium",
            timeout=AGENT_TIMEOUT_SECONDS,
            retry_attempts=0,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            prompt_cost_per_million_tokens=0.20,
            completion_cost_per_million_tokens=1.20,
            cost_rate_provenance=provenance,
        )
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
            result = await Agent(
                name="ish_tau2_agent", model_config=model,
                instructions=self.domain_policy, tools=wrapped,
                max_turns=MAX_NATIVE_MODEL_CALLS,
            ).run_async(prompt)
        except BaseException:
            with BUDGET.lock:
                BUDGET.reserved -= reservation
            raise

        raw_usages = list(getattr(result, "model_usages", []) or [])
        usages = []
        for item in raw_usages:
            usages.append(
                {
                    "prompt_tokens": int(item.prompt_tokens or 0),
                    "completion_tokens": int(item.completion_tokens or 0),
                    "latency_ms": float(item.latency_ms or 0.0),
                    "model": item.model or self.model_name,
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


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    from ish import Security

    Security.sanitize("")


_preload_ish_native_library()
