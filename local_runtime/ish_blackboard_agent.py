"""Build the ISH local replay agent with Blackboard enabled."""

from __future__ import annotations
from typing import Any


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
    from ish import Agent, MockModel, ModelResponse, ToolCall, tool
    from ish.context import Context

    def lookup_weather(city: str) -> str:
        return tool_result if city == expected_city else "No observation."

    lookup_weather = tool(name=tool_name, description=tool_description)(lookup_weather)
    model = MockModel(
        responses=[
            ModelResponse(
                tool_calls=[ToolCall(name=tool_name, arguments=tool_arguments)]
            ),
            ModelResponse(content=final_answer),
        ]
    )
    return Agent(
        name="local_replay_benchmark",
        context=Context(),
        instructions=system,
        model=model,
        tools=[lookup_weather],
        max_turns=3,
        persistence=persistence,
    )
