"""Framework-native agent builder; shared task policy and measurement live in run.py."""

from __future__ import annotations
import sys
from pathlib import Path
from run import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_utils import save_attempt_trace, to_jsonable

FRAMEWORK = "deepagents"


async def _execute_agent(
    workload: str, endpoint: str, key: str, model_name: str, usage: Usage
) -> str:
    from deepagents import create_deep_agent
    from deepagents.backends.filesystem import FilesystemBackend
    from langchain_core.callbacks.base import BaseCallbackHandler
    from langchain_openai import ChatOpenAI
    from tempfile import TemporaryDirectory
    import shutil

    class Meter(BaseCallbackHandler):
        def __init__(self):
            self.model_exchanges = []

        def _start_model_timer(self, **kwargs):
            run_id = str(kwargs.get("run_id", ""))
            seen = getattr(self, "_seen_model_runs", set())
            if run_id and run_id not in seen:
                seen.add(run_id)
                self._seen_model_runs = seen
                count = getattr(self, "_model_call_count", 0) + 1
                self._model_call_count = count
                if count > MAX_MODEL_CALLS:
                    raise RuntimeError(f"Agent exceeded {MAX_MODEL_CALLS} model calls")
            if run_id:
                starts = getattr(self, "_model_starts", None)
                if starts is None:
                    self._model_starts = starts = {}
                starts[run_id] = time.perf_counter()

        def on_llm_start(self, serialized, prompts, **kwargs):
            self._start_model_timer(**kwargs)

        def on_chat_model_start(self, serialized, messages, **kwargs):
            self._start_model_timer(**kwargs)
            self.model_exchanges.append({"run_id": str(kwargs.get("run_id", "")),
                                         "request": {"messages": to_jsonable(messages),
                                                     "invocation_params": to_jsonable(kwargs.get("invocation_params", {}))},
                                         "responses": []})

        def on_llm_end(self, response, **kwargs):
            run_id = str(kwargs.get("run_id", ""))
            exchange = next((item for item in reversed(self.model_exchanges) if item["run_id"] == run_id), None)
            if exchange is not None:
                exchange["responses"].append(to_jsonable(response))
            started = getattr(self, "_model_starts", {}).pop(run_id, None)
            if started is not None:
                usage.model_latency_ms += (time.perf_counter() - started) * 1000
            usage.calls += 1
            for generations in response.generations:
                for generation in generations:
                    message = getattr(generation, "message", None)
                    metadata = getattr(message, "usage_metadata", None) or {}
                    prompt = int(metadata.get("input_tokens", 0) or 0)
                    completion = int(metadata.get("output_tokens", 0) or 0)
                    usage.prompt_tokens += prompt
                    usage.completion_tokens += completion
                    usage.add_model_call("agent", prompt, completion)

        def on_tool_start(self, serialized, input_str, **kwargs):
            name = (serialized or {}).get("name", "")
            if name == "task" or name in {
                "ls",
                "read_file",
                "write_file",
                "edit_file",
                "delete",
                "glob",
                "grep",
            }:
                usage.tool_invocations += 1
                usage.tool_names.append(name)
                if name == "read_file":
                    match = re.search(r"skills/([^/]+)/SKILL\.md", str(input_str))
                    if match:
                        usage.skill_sources.append(match.group(1))

    meter = Meter()
    # Skills must be visible through DeepAgents' backend; stage a per-run catalog.
    with TemporaryDirectory(prefix="ish-benchmark-deepagents-") as temp_root:
        if workload == "progressive_skills":
            skill_root = Path(temp_root) / "skills"
            shutil.copytree(SKILL_DIR, skill_root)
            expected = {
                p.name for p in SKILL_DIR.iterdir() if (p / "SKILL.md").is_file()
            }
            copied = {
                p.name for p in skill_root.iterdir() if (p / "SKILL.md").is_file()
            }
            if copied != expected:
                raise RuntimeError(
                    f"DeepAgents skill catalog mismatch: expected {len(expected)}, copied {len(copied)}"
                )
            backend_root = Path(temp_root)
            skill_paths = ["skills"]
        else:
            backend_root = Path(temp_root)
            skill_paths = []
        backend = FilesystemBackend(root_dir=backend_root, virtual_mode=True)
        model = ChatOpenAI(
            model=model_name,
            base_url=endpoint,
            api_key=key,
            default_headers={"api-key": key},
            use_responses_api=True,
            store=False,
            **model_request_kwargs(model_name),
            max_tokens=MAX_OUTPUT_TOKENS,
            request_timeout=180.0,
            max_retries=0,
        )
        tools = (
            [fn for _, _, fn in _fixture_functions(workload, usage)]
            if workload in TOOL_FIXTURES
            else []
        )
        started = time.perf_counter()
        agent = create_deep_agent(
            model=model,
            tools=tools,
            system_prompt=WORKLOADS[workload]["system"],
            skills=skill_paths,
            backend=backend,
        )
        if workload == "stateful_policy_dialogue":
            messages: list[Any] = []
            result = {}
            for turn, prompt in enumerate(WORKLOADS[workload]["turns"], start=1):
                usage.current_turn = turn
                messages.append({"role": "user", "content": prompt})
                result = await agent.ainvoke(
                    {"messages": messages}, config={"callbacks": [meter]}
                )
                messages = result.get("messages", messages)
        else:
            result = await agent.ainvoke(
                {
                    "messages": [
                        {"role": "user", "content": WORKLOADS[workload]["prompt"]}
                    ]
                },
                config={"callbacks": [meter]},
            )
            messages = result.get("messages", [])
        usage.trace_path = save_attempt_trace(
            root=Path(__file__).resolve().parent, suite="source_grounded_skills", framework=FRAMEWORK,
            sample_id=workload,
            config={"model": model_name, "endpoint": endpoint, "system": WORKLOADS[workload]["system"],
                    "prompt": WORKLOADS[workload].get("prompt"), "turns": WORKLOADS[workload].get("turns"),
                    "reasoning_effort": REASONING_EFFORT, "temperature": None,
                    "max_model_calls": MAX_MODEL_CALLS, "max_output_tokens": MAX_OUTPUT_TOKENS,
                    "skills": skill_paths},
            result={"history": to_jsonable(messages), "model_exchanges": to_jsonable(meter.model_exchanges),
                    "tool_events": to_jsonable(getattr(usage, "tool_events", [])),
                    "model_call_details": to_jsonable(getattr(usage, "model_call_details", []))},
        )
        return _last_text(getattr(messages[-1], "content", "") if messages else "")


def build_agent(*args, **kwargs):
    async def execute():
        return await _execute_agent(*args, **kwargs)

    return execute
