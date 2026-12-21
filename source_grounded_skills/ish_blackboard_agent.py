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
    from ish import Agent, Context, ModelConfig, ProviderKind, Skills

    # Include framework construction and the first call, as the comparator
    # frameworks build their execution objects before invoking them.
    started = time.perf_counter()
    model_config = ModelConfig(
        provider=ProviderKind.OPENAI_RESPONSES,
        name=model_name,
        base_url=endpoint,
        api_key=key,
        timeout=180.0,
        retry_attempts=0,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        **model_request_kwargs(model_name),
    )
    responses = []
    owned: list[Any] = []
    try:
        agent_kwargs: dict[str, Any] = {}
        if workload in TOOL_FIXTURES:
            raise RuntimeError("source_grounded_skills defines no host-tool workloads")
        if workload == "progressive_skills":
            # Successor of 0.1.0 `Agent(skills=SkillRegistry(search_paths=[SKILL_DIR]))`: a
            # Skills object on the agent. Rust adds the search_skills / read_skill /
            # activate_skill tools and the catalog prompt block.
            expected = {p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file()}
            skills = Skills()
            owned.append(skills)
            loaded = set(skills.add_search_path(str(SKILL_DIR)).loaded or [])
            if loaded != expected:
                raise RuntimeError(
                    f"ISH skill catalog mismatch: expected {len(expected)}, loaded {len(loaded)}"
                )
            agent_kwargs["skills"] = skills
        # Successor of 0.1.0 `Context()`: a default context (all context tools,
        # not blackboard_only) mounted on the agent.
        context = Context()
        owned.append(context)
        agent_kwargs["context"] = context
        agent = Agent(
            name="benchmark_agent",
            instructions=WORKLOADS[workload]["system"],
            model_config=model_config,
            max_turns=MAX_MODEL_CALLS,
            **agent_kwargs,
        )

        if workload == "stateful_policy_dialogue":
            history = None
            for turn, prompt in enumerate(WORKLOADS[workload]["turns"], start=1):
                usage.current_turn = turn
                run_options = {} if history is None else {"history": history}
                response = await agent.run_async(prompt, **run_options)
                history = response.history
                responses.append(response)
        else:
            responses.append(await agent.run_async(WORKLOADS[workload]["prompt"]))
    finally:
        for obj in owned:
            obj.close()
    response = responses[-1]
    for item in responses:
        usages = getattr(item, "model_usages", []) or []
        usage.calls += len(usages)
        usage.prompt_tokens += int(getattr(item, "prompt_tokens", 0) or 0)
        usage.completion_tokens += int(getattr(item, "completion_tokens", 0) or 0)
        # Present the typed `ModelUsage` fields under the keys run.py's `_record_model_usages` reads.
        _record_model_usages(
            usage,
            [
                {
                    "prompt_tokens": u.prompt_tokens,
                    "completion_tokens": u.completion_tokens,
                    "latency_ms": float(u.latency_ms or 0.0),
                }
                for u in usages
            ],
            "agent",
        )
    if workload == "progressive_skills":
        _record_skill_history(
            getattr(response, "history", []) or [],
            usage,
        )
    usage.trace_path = save_attempt_trace(
        root=Path(__file__).resolve().parent, suite="source_grounded_skills",
        framework=FRAMEWORK, sample_id=workload,
        config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                "reasoning_effort": REASONING_EFFORT, "temperature": None,
                "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                "skill_catalog": sorted(p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file())},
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


def _preload_ish_native_library() -> None:
    """Load the native library when this adapter is imported, as the 0.1.0 extension module did on import,
    so the one-time load is not timed inside the first measured run."""
    from ish import Security

    Security.sanitize("")


_preload_ish_native_library()
