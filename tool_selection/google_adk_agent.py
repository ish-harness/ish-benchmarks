"""Framework-native agent builder; shared task policy and measurement live in run.py."""

from __future__ import annotations
import sys
from pathlib import Path
from run import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "google_adk"


async def _execute_agent(
    workload: str, endpoint: str, key: str, model_name: str, usage: Usage
) -> str:
    from google.adk.agents import Agent
    from google.adk.integrations.openai import OpenAIResponsesLlm
    from google.adk.runners import InMemoryRunner
    from google.adk.tools.skill_toolset import SkillDiscoveryMode, SkillToolset
    from google.adk.skills import load_skill_from_dir
    from openai import AsyncOpenAI
    from google.genai import types

    started = time.perf_counter()
    client = AsyncOpenAI(
        api_key=key,
        base_url=endpoint,
        timeout=REQUEST_TIMEOUT_SECONDS,
        max_retries=0,
        default_headers={"api-key": key},
    )
    llm = OpenAIResponsesLlm(
        model=model_name,
        client=client,
        reasoning={"effort": "medium"},
        store=False,
    )
    instrument_adk_model(llm, usage)
    tools: list[Any] = _adk_tools(workload, usage) if workload in TOOL_FIXTURES else []
    def before_tool_callback(tool: Any, args: dict[str, Any], context: Any) -> None:
        name = getattr(tool, "name", "")
        if name in {
            "activate_skill",
            "read_skill",
            "search_skills",
            "load_skill",
            "load_skill_resource",
            "run_skill_script",
        }:
            skill_name = args.get("skill_name") or args.get("name") or args.get("skill")
            if skill_name:
                usage.skill_sources.append(str(skill_name))
            usage.tool_names.append(name)
            usage.tool_invocations += 1

    if workload == "progressive_skills":
        skills = [
            load_skill_from_dir(path)
            for path in sorted(SKILL_DIR.iterdir())
            if (path / "SKILL.md").is_file()
        ]
        expected = {p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file()}
        if {skill.name for skill in skills} != expected:
            raise RuntimeError("ADK skill catalog mismatch")
        tools = [SkillToolset(skills=skills, discovery_mode=SkillDiscoveryMode.LAZY)]
    agent = Agent(
        name="benchmark_agent",
        model=llm,
        instruction=WORKLOADS[workload]["system"],
        tools=tools,
        generate_content_config=types.GenerateContentConfig(
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
        before_tool_callback=before_tool_callback,
    )
    runner = InMemoryRunner(agent=agent, app_name="ish_live_benchmark")
    user_messages = WORKLOADS[workload].get(
        "turns", [WORKLOADS[workload].get("prompt", "")]
    )
    outputs: list[str] = []
    all_events: list[Any] = []
    for turn, prompt in enumerate(user_messages, start=1):
        usage.current_turn = turn
        events = await runner.run_debug(
            prompt,
            user_id="tool-selection-benchmark",
            session_id="tool-selection-benchmark",
            quiet=True,
        )
        all_events.extend(events)
        for event in events:
            metadata = getattr(event, "usage_metadata", None)
            if metadata:
                usage.prompt_tokens += int(getattr(metadata, "prompt_token_count", 0) or 0)
                usage.completion_tokens += int(
                    getattr(metadata, "candidates_token_count", 0) or 0
                )
            content = getattr(event, "content", None)
            for part in getattr(content, "parts", []) if content else []:
                if getattr(part, "text", None):
                    outputs.append(part.text)
                # Tool calls are counted at the ADK Python callable, not again
                # from the matching FunctionCall event.
    usage.trace_path = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="tool_selection", framework=FRAMEWORK,
        sample_id=workload,
        config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS},
        result={"history": to_jsonable(all_events), "content": outputs[-1] if outputs else "",
                "tool_events": to_jsonable(getattr(usage, "tool_events", [])),
                "model_exchanges": to_jsonable(getattr(usage, "model_exchanges", []))},
    )
    return outputs[-1] if outputs else ""


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
