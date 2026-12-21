"""Build ISH's native three-step order investigation workflow (ish-harness 0.2.1)."""

from __future__ import annotations
import inspect
from typing import Any


def build_workflow(ctx: dict[str, Any], *, blackboard: bool = False):
    from ish import Agent, Context, Graph, ModelConfig, ProviderKind, Tool, Workflow
    from run import MAX_MODEL_CALLS_PER_STAGE, MAX_OUTPUT_TOKENS

    usage = ctx["usage"]
    tools = ctx["tools"]
    names = ("lookup_order", "lookup_shipment", "lookup_resolution_policy")
    outputs = []

    # Tools mirror the schemas the 0.1.0 `tool(fn)` helper derived from each
    # function: string parameters, all required, docstring as description. The full
    # JSON Schema form keeps the bytes sent to the model unchanged.
    def ish_tool(name: str, fn) -> Tool:
        params = list(inspect.signature(fn).parameters)
        schema: dict[str, Any] = {"type": "object", "properties": {p: {"type": "string"} for p in params}}
        if params:
            schema["required"] = params
        return Tool(
            name, inspect.getdoc(fn), "",
            lambda arguments, _cancel, fn=fn: fn(**(arguments or {})),
            schema=schema, read_only=True, mutates=False,
        )

    def model_config() -> ModelConfig:
        return ModelConfig(
            provider=ProviderKind.OPENAI_RESPONSES,
            name=ctx["model_name"],
            base_url=ctx["endpoint"],
            api_key=ctx["key"],
            timeout=180.0,
            retry_attempts=0,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            **ctx["model_options"],
        )

    async def execute():
        # Blackboard condition: one shared context for all three stage agents
        # (0.1.0 `Context()`), default mode = full context tools and prompt block.
        context = Context() if blackboard else None

        def run_stage(name: str, fn, prompt: str) -> str:
            agent = Agent(
                name=name,
                model_config=model_config(),
                instructions=ctx["system"],
                tools=[ish_tool(name, fn)],
                max_turns=MAX_MODEL_CALLS_PER_STAGE,
                **({"context": context} if context is not None else {}),
            )
            result = agent.run(prompt)
            outputs.append(result)
            return result.content

        # Each node function receives the workflow state and returns the next state.
        def order_stage(state, _cancel):
            content = run_stage(names[0], tools[0], ctx["order_prompt"])
            return {**state, "order_result": content}

        def shipment_stage(state, _cancel):
            content = run_stage(
                names[1], tools[1],
                ctx["shipment_prompt"].format(order_result=state["order_result"]),
            )
            return {**state, "shipment_result": content}

        def policy_stage(state, _cancel):
            content = run_stage(
                names[2], tools[2],
                ctx["policy_prompt"].format(
                    order_result=state["order_result"],
                    shipment_result=state["shipment_result"],
                ),
            )
            return {**state, "answer": content}

        stages = {"order": order_stage, "shipment": shipment_stage, "policy": policy_stage}
        graph = Graph(entry="order")
        workflow = Workflow("order_investigation")
        try:
            for node, fn in stages.items():
                graph.add_node(node, fn)
            graph.add_edge("order", "shipment")
            graph.add_edge("shipment", "policy")
            graph.add_edge("policy", "END")
            run = await workflow.run_graph_async(graph, {})
        finally:
            workflow.close()
            graph.close()
            if context is not None:
                context.close()

        result = run.state or {}
        usage.workflow_state = result
        usage.model_histories = [getattr(item, "history", []) for item in outputs]
        for response in outputs:
            usages = getattr(response, "model_usages", []) or []
            usage.model_calls += len(usages)
            usage.prompt_tokens += int(getattr(response, "prompt_tokens", 0) or 0)
            usage.completion_tokens += int(getattr(response, "completion_tokens", 0) or 0)
            usage.model_latency_ms += sum(
                float(item.latency_ms or 0.0)
                for item in usages
            )
        return str(result.get("answer", ""))

    return execute


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    from ish import Security

    Security.sanitize("")


_preload_ish_native_library()
