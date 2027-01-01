"""Build the ISH local replay agent with Blackboard enabled."""

from __future__ import annotations
from typing import Any


class ReplayAgent:
    """Runs one deterministic replay through an ish-harness 0.2.1 `Agent`.

    The scripted model is the agent's host `model_handler` (two fixed responses:
    the lookup_weather tool call, then the final answer). `model` exposes the replay
    transcript with the names the runner reads (call_history, responses).
    """

    def __init__(self, agent: Any, call_history: list, responses: list):
        self._agent = agent
        self.model = type("ScriptedModel", (), {})()
        self.model.call_history = call_history
        self.model.responses = responses

    async def run(self, prompt: str) -> Any:
        return await self._agent.run_async(prompt)


def build_agent(
    *,
    system: str,
    tool_name: str,
    tool_description: str,
    tool_result: str,
    tool_arguments: dict,
    expected_city: str,
    final_answer: str,
    persistence: Any,
):
    from ish import Agent, Context, Tool
    from ish.types import ModelResponse, ToolCall

    def lookup_weather(arguments: dict, _cancellation: Any) -> str:
        city = (arguments or {}).get("city")
        return tool_result if city == expected_city else "No observation."

    weather = Tool(
        tool_name,
        tool_description,
        "",
        lookup_weather,
        schema={
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
        read_only=True,
        mutates=False,
    )
    responses = [
        ModelResponse(tool_calls=[ToolCall(name=tool_name, arguments=tool_arguments)]),
        ModelResponse(content=final_answer),
    ]
    call_history: list = []

    def scripted_model(request: Any, _chunks: Any) -> ModelResponse:
        call_history.append(request)
        return responses[len(call_history) - 1]

    context = Context()
    # Construction creates the Rust handle (eager), so build_agent, which runs before the timer starts, owns the setup cost.
    agent = Agent(
        name="local_replay_benchmark",
        instructions=system,
        tools=[weather],
        model_handler=scripted_model,
        context=context,
        max_turns=3,
    )
    return ReplayAgent(agent, call_history, responses)


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    from ish import Security

    Security.sanitize("")


_preload_ish_native_library()
