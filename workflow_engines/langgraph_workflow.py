"""Build the LangGraph StateGraph native order investigation workflow."""

from __future__ import annotations

import time
from typing import Any, TypedDict


class State(TypedDict, total=False):
    order: str
    shipment: str
    answer: str
    active_prompt: str
    active_call: Any
    messages: list[Any]


def build_workflow(ctx: dict[str, Any]):
    from langchain_core.callbacks import AsyncCallbackHandler
    from langchain_core.messages import HumanMessage, SystemMessage
    from langchain_core.runnables import RunnableConfig
    from langchain_core.tools import StructuredTool
    from langchain_openai import ChatOpenAI
    from langgraph.graph import END, START, StateGraph
    from langgraph.prebuilt import ToolNode
    from run import MAX_MODEL_CALLS, MAX_OUTPUT_TOKENS

    usage = ctx["usage"]
    tools = ctx["tools"]

    class Meter(AsyncCallbackHandler):
        def __init__(self):
            self.starts = {}
            self.model_calls = 0
            self.model_exchanges = []

        async def on_chat_model_start(self, serialized, messages, *, run_id, **kwargs):
            self.model_calls += 1
            if self.model_calls > MAX_MODEL_CALLS:
                raise RuntimeError(f"Workflow exceeded {MAX_MODEL_CALLS} model calls")
            self.starts[str(run_id)] = time.perf_counter()
            self.model_exchanges.append({
                "run_id": str(run_id),
                "request": {"messages": messages, "invocation_params": kwargs.get("invocation_params", {})},
                "responses": [],
            })

        async def on_llm_end(self, response, *, run_id, **kwargs):
            started = self.starts.pop(str(run_id), None)
            if started is not None:
                usage.model_latency_ms += (time.perf_counter() - started) * 1000
            usage.model_calls += 1
            exchange = next((item for item in reversed(self.model_exchanges) if item["run_id"] == str(run_id)), None)
            if exchange is not None:
                exchange["responses"].append(response)
            generations = getattr(response, "generations", [])
            if generations and generations[0]:
                metadata = (
                    getattr(
                        getattr(generations[0][0], "message", None),
                        "usage_metadata",
                        None,
                    )
                    or {}
                )
                usage.prompt_tokens += int(metadata.get("input_tokens", 0) or 0)
                usage.completion_tokens += int(metadata.get("output_tokens", 0) or 0)

    model = ChatOpenAI(
        model=ctx["model_name"],
        base_url=ctx["endpoint"],
        api_key=ctx["key"],
        default_headers={"api-key": ctx["key"]},
        use_responses_api=True,
        store=False,
        request_timeout=180.0,
        max_retries=0,
        max_tokens=MAX_OUTPUT_TOKENS,
        **ctx["model_options"],
    )
    meter = Meter()
    names = ("lookup_order", "lookup_shipment", "lookup_resolution_policy")
    keys = ("order", "shipment", "answer")
    stage_names = ("order", "shipment", "policy")

    def stage_prompt(stage: str, state: State) -> str:
        if stage == "order":
            return ctx["order_prompt"]
        if stage == "shipment":
            return ctx["shipment_prompt"].format(order_result=state["order"])
        return ctx["policy_prompt"].format(
            order_result=state["order"], shipment_result=state["shipment"]
        )

    builder = StateGraph(State)
    builder.add_edge(START, "order_model")

    for index, stage in enumerate(stage_names):
        tool_name = names[index]
        native_tool = StructuredTool.from_function(
            tools[index], name=tool_name, description=tools[index].__doc__ or tool_name
        )

        async def call_model(
            state: State,
            config: RunnableConfig,
            stage_name: str = stage,
            expected_tool: str = tool_name,
            model_tool: Any = native_tool,
        ):
            prompt = stage_prompt(stage_name, state)
            call = await model.bind_tools([model_tool]).ainvoke(
                [SystemMessage(content=ctx["system"]), HumanMessage(content=prompt)],
                config={**config, "callbacks": [meter]},
            )
            if len(call.tool_calls) != 1 or call.tool_calls[0]["name"] != expected_tool:
                raise RuntimeError(f"Invalid call for {expected_tool} stage")
            return {"messages": [call], "active_prompt": prompt, "active_call": call}

        async def finalize_stage(
            state: State, config: RunnableConfig, result_key: str = keys[index]
        ):
            tool_result = state["messages"][-1]
            follow = await model.ainvoke(
                [
                    SystemMessage(content=ctx["system"]),
                    HumanMessage(content=state["active_prompt"]),
                    state["active_call"],
                    tool_result,
                ],
                config={**config, "callbacks": [meter]},
            )
            return {result_key: str(follow.content)}

        model_node = f"{stage}_model"
        tool_node = f"{stage}_tools"
        result_node = f"{stage}_result"
        builder.add_node(model_node, call_model)
        builder.add_node(tool_node, ToolNode([native_tool]))
        builder.add_node(result_node, finalize_stage)
        builder.add_edge(model_node, tool_node)
        builder.add_edge(tool_node, result_node)
        if index < len(stage_names) - 1:
            builder.add_edge(result_node, f"{stage_names[index + 1]}_model")
        else:
            builder.add_edge(result_node, END)

    graph = builder.compile()

    async def execute():
        result = await graph.ainvoke({"messages": []}, config={"callbacks": [meter]})
        usage.model_exchanges = meter.model_exchanges
        usage.workflow_state = result
        return str(result.get("answer", ""))

    return execute
