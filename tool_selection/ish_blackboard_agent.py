"""Framework-native agent builder; shared task policy and measurement live in run.py."""

from __future__ import annotations
from run import *
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "ish_blackboard"


async def _execute_agent(
    workload: str, endpoint: str, key: str, model_name: str, usage: Usage
) -> str:
    from ish import Agent
    from ish.context import Context
    from ish.integrations.models import OpenAIResponsesModel
    from ish.skills import SkillRegistry

    # Include framework construction and the first call. ISH builds its native
    # native runner lazily inside Agent.run(), while comparator frameworks build
    # their execution objects before invoking them.
    started = time.perf_counter()
    model = OpenAIResponsesModel(
        model=model_name,
        base_url=endpoint,
        api_key=key,
        timeout=REQUEST_TIMEOUT_SECONDS,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        retry_attempts=0,
        **model_request_kwargs(model_name),
    )
    kwargs: dict[str, Any] = {
        "context": Context(),
        "name": "benchmark_agent",
        "instructions": WORKLOADS[workload]["system"],
        "model": model,
        "max_turns": MAX_MODEL_CALLS,
    }
    if workload in TOOL_FIXTURES:
        kwargs["tools"] = _ish_tools(workload, usage)
    elif workload == "progressive_skills":
        registry = SkillRegistry(search_paths=[SKILL_DIR])
        expected = {p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file()}
        loaded = {skill.name for skill in registry.list_skills()}
        if loaded != expected:
            raise RuntimeError(
                f"ISH skill catalog mismatch: expected {len(expected)}, loaded {len(loaded)}"
            )
        kwargs["skills"] = registry
    agent = Agent(**kwargs)
    # The agent may wrap/replace the provided provider during setup;
    # instrument the exact instance its Runner invokes.
    responses = []
    if workload in {"stateful_policy_dialogue", "multi_turn_inventory_action"}:
        history = None
        for turn, prompt in enumerate(WORKLOADS[workload]["turns"], start=1):
            usage.current_turn = turn
            response = await agent.run(prompt, existing_history=history)
            history = response.history
            responses.append(response)
    else:
        response = await agent.run(WORKLOADS[workload]["prompt"])
        responses.append(response)
    response = responses[-1]
    for item in responses:
        usages = getattr(item, "model_usages", []) or []
        usage.calls += len(usages)
        usage.prompt_tokens += int(getattr(item, "prompt_tokens", 0) or 0)
        usage.completion_tokens += int(getattr(item, "completion_tokens", 0) or 0)
        _record_model_usages(usage, usages, "agent")
    if workload == "progressive_skills":
        _record_skill_history(getattr(response, "history", []), usage)
    usage.trace_path = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="tool_selection",
        framework=FRAMEWORK, sample_id=workload,
        config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "tool_names": [getattr(t, "name", str(t)) for t in kwargs.get("tools", [])]},
        result={"history": to_jsonable(getattr(response, "history", [])),
                "model_usages": to_jsonable(getattr(response, "model_usages", [])),
                "content": getattr(response, "content", ""),
                "tool_events": to_jsonable(getattr(usage, "tool_events", []))},
    )
    return _last_text(getattr(response, "content", ""))


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
