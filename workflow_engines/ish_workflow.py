"""Build ISH's native three-step order investigation workflow."""

from __future__ import annotations
from typing import Any


def build_workflow(ctx: dict[str, Any], *, blackboard: bool = False):
    from ish import Agent, step, tool, workflow
    from ish.integrations.models import OpenAIResponsesModel
    from run import MAX_MODEL_CALLS_PER_STAGE, MAX_OUTPUT_TOKENS
    from ish.context import Context

    usage = ctx["usage"]
    tools = ctx["tools"]
    agents = []
    shared_context = Context() if blackboard else None
    for name, fn in zip(
        ("lookup_order", "lookup_shipment", "lookup_resolution_policy"), tools
    ):
        model = OpenAIResponsesModel(
            model=ctx["model_name"],
            base_url=ctx["endpoint"],
            api_key=ctx["key"],
            timeout=180.0,
            retry_attempts=0,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            **ctx["model_options"],
        )
        agents.append(
            Agent(
                name=name,
                instructions=ctx["system"],
                model=model,
                tools=[tool(fn, name=name)],
                max_turns=MAX_MODEL_CALLS_PER_STAGE,
                **({"context": shared_context} if shared_context is not None else {}),
            )
        )
    outputs = []

    @step(name="order")
    async def order_stage(state):
        result = await agents[0].run(ctx["order_prompt"])
        outputs.append(result)
        return {**state, "order_result": result.content}

    @step(name="shipment")
    async def shipment_stage(state):
        result = await agents[1].run(
            ctx["shipment_prompt"].format(order_result=state["order_result"])
        )
        outputs.append(result)
        return {**state, "shipment_result": result.content}

    @step(name="policy")
    async def policy_stage(state):
        result = await agents[2].run(
            ctx["policy_prompt"].format(
                order_result=state["order_result"],
                shipment_result=state["shipment_result"],
            )
        )
        outputs.append(result)
        return {**state, "answer": result.content}

    graph = workflow(
        [order_stage, shipment_stage, policy_stage], name="order_investigation"
    )

    async def execute():
        result = await graph.run({})
        usage.workflow_state = result
        usage.model_histories = [getattr(item, "history", []) for item in outputs]
        for response in outputs:
            usages = getattr(response, "model_usages", []) or []
            usage.model_calls += len(usages)
            usage.prompt_tokens += int(getattr(response, "prompt_tokens", 0) or 0)
            usage.completion_tokens += int(
                getattr(response, "completion_tokens", 0) or 0
            )
            usage.model_latency_ms += sum(
                float(
                    (
                        item.get("latency_ms", 0.0)
                        if isinstance(item, dict)
                        else getattr(item, "latency_ms", 0.0)
                    )
                    or 0.0
                )
                for item in usages
            )
        return str(result.get("answer", ""))

    return execute
