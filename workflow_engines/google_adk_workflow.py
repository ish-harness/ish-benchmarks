"""Build the Google ADK v2 graph Workflow for order investigation."""

from __future__ import annotations
import time
from typing import Any


def build_workflow(ctx: dict[str, Any]):
    from google.adk import Agent, Workflow
    from google.adk.integrations.openai import OpenAIResponsesLlm
    from google.adk.runners import InMemoryRunner
    from openai import AsyncOpenAI
    from google.genai import types
    from run import MAX_MODEL_CALLS, MAX_OUTPUT_TOKENS

    usage = ctx["usage"]
    tools = ctx["tools"]
    client = AsyncOpenAI(
        api_key=ctx["key"],
        base_url=ctx["endpoint"],
        timeout=180.0,
        max_retries=0,
        default_headers={"api-key": ctx["key"]},
    )
    model = OpenAIResponsesLlm(
        model=ctx["model_name"],
        client=client,
        reasoning={"effort": "medium"},
        store=False,
    )
    original = model.generate_content_async
    model_call_count = 0
    model_exchanges = []

    async def measured(request, stream=False):
        nonlocal model_call_count
        model_call_count += 1
        if model_call_count > MAX_MODEL_CALLS:
            raise RuntimeError(f"Workflow exceeded {MAX_MODEL_CALLS} model calls")
        began = time.perf_counter()
        exchange = {"request": request, "responses": []}
        model_exchanges.append(exchange)
        try:
            async for item in original(request, stream=stream):
                exchange["responses"].append(item)
                yield item
        finally:
            usage.model_latency_ms += (time.perf_counter() - began) * 1000

    object.__setattr__(model, "generate_content_async", measured)
    generation = types.GenerateContentConfig(max_output_tokens=MAX_OUTPUT_TOKENS)

    stage_state: dict[str, str] = {}

    def prepare_shipment_prompt(node_input: str) -> str:
        stage_state["order_result"] = node_input
        return ctx["shipment_prompt"].format(order_result=node_input)

    def prepare_policy_prompt(node_input: str) -> str:
        shipment_result = node_input
        stage_state["shipment_result"] = shipment_result
        return ctx["policy_prompt"].format(
            order_result=stage_state["order_result"],
            shipment_result=shipment_result,
        )

    order = Agent(
        name="lookup_order",
        model=model,
        mode="single_turn",
        instruction=ctx["system"],
        tools=[tools[0]],
        output_key="order_result",
        generate_content_config=generation,
    )
    shipment = Agent(
        name="lookup_shipment",
        model=model,
        mode="single_turn",
        instruction=ctx["system"],
        tools=[tools[1]],
        output_key="shipment_result",
        generate_content_config=generation,
    )
    policy = Agent(
        name="lookup_policy",
        model=model,
        mode="single_turn",
        instruction=ctx["system"],
        tools=[tools[2]],
        generate_content_config=generation,
    )
    graph = Workflow(
        name="order_investigation",
        edges=[
            (
                "START",
                order,
                prepare_shipment_prompt,
                shipment,
                prepare_policy_prompt,
                policy,
            )
        ],
    )
    runner = InMemoryRunner(node=graph, app_name="ish_workflow_benchmark")

    async def execute():
        answer = []
        events = await runner.run_debug([ctx["order_prompt"]], quiet=True)
        usage.model_events = events
        usage.model_exchanges = model_exchanges
        for event in events:
            metadata = getattr(event, "usage_metadata", None)
            if metadata:
                usage.model_calls += 1
                usage.prompt_tokens += int(
                    getattr(metadata, "prompt_token_count", 0) or 0
                )
                usage.completion_tokens += int(
                    getattr(metadata, "candidates_token_count", 0) or 0
                )
            for part in (
                getattr(getattr(event, "content", None), "parts", [])
                if getattr(event, "content", None)
                else []
            ):
                if getattr(part, "text", None):
                    answer.append(part.text)
        return answer[-1] if answer else ""

    return execute
