"""Run a cost-bounded framework sample on official τ²-bench text-v1 tasks."""

from __future__ import annotations

import argparse
import asyncio
import copy
import contextvars
import importlib
import inspect
import json
import os
import statistics
import sys
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from dotenv import dotenv_values

sys.modules.setdefault("run", sys.modules[__name__])
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from trace_utils import save_attempt_trace, to_jsonable
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)
TAU2_COMMIT = "033bf082f48e4a3c6a1256208e93cf2ce9c3bb6f"
MAX_ESTIMATED_USD = 5.0
INPUT_USD_PER_M = 0.20
OUTPUT_USD_PER_M = 1.20
MAX_OUTPUT_TOKENS = 1024
MAX_NATIVE_MODEL_CALLS = 12
AGENT_TIMEOUT_SECONDS = 180
PARITY_POLICY = {
    "max_model_calls_per_agent_turn": MAX_NATIVE_MODEL_CALLS,
    "max_output_tokens_per_call": MAX_OUTPUT_TOKENS,
    "temperature": None,
    "reasoning_effort": "medium",
    "retry_attempts": 0,
    "timeout_seconds": AGENT_TIMEOUT_SECONDS,
    "max_total_tokens_per_framework": None,
    "per_framework_cost_cap_usd": None,
    "suite_estimated_spend_cap_usd": MAX_ESTIMATED_USD,
    "same_tau2_tool_schemas_for_all_frameworks": True,
    # DeepAgents is evaluated with its native built-in tools enabled. These
    # framework capabilities are intentionally outside the shared τ² tool set.
    "deepagents_native_default_tools_enabled": True,
}
FRAMEWORKS = ("ish", "ish_blackboard", "langchain", "deepagents", "adk")


@dataclass
class Budget:
    spent: float = 0.0
    reserved: float = 0.0
    requests: list[dict[str, Any]] = field(default_factory=list)
    lock: threading.Lock = field(default_factory=threading.Lock)

    def reserve(self, prompt_size_bytes: int, output_cap: int) -> float:
        # UTF-8 bytes conservatively upper-bound most text tokenizers. Add 1k
        # tokens for provider framing and reserve the complete output allowance.
        reservation = (
            ((prompt_size_bytes + 4096) * INPUT_USD_PER_M)
            + output_cap * OUTPUT_USD_PER_M
        ) / 1_000_000
        with self.lock:
            if self.spent + self.reserved + reservation > MAX_ESTIMATED_USD:
                raise RuntimeError("Request blocked before send: estimated spend would exceed $5")
            self.reserved += reservation
        return reservation

    def settle(self, reservation: float, prompt_tokens: int, completion_tokens: int,
               elapsed_ms: float, role: str, model: str,
               trace_request: Any = None, trace_response: Any = None) -> None:
        actual = (prompt_tokens * INPUT_USD_PER_M + completion_tokens * OUTPUT_USD_PER_M) / 1_000_000
        with self.lock:
            self.reserved -= reservation
            self.spent += actual
            item = {
                "role": role,
                "model": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "latency_ms": elapsed_ms,
                "estimated_cost_usd": actual,
            }
            if trace_request is not None:
                item["request"] = to_jsonable(trace_request)
            if trace_response is not None:
                item["response"] = to_jsonable(trace_response)
            self.requests.append(item)

    def settle_many(self, reservation: float, usages: list[dict[str, Any]],
                    role: str, model: str) -> None:
        """Settle one aggregate preflight reservation from native per-call usage."""
        requests = []
        total_cost = 0.0
        for usage in usages:
            prompt_tokens = int(usage.get("prompt_tokens", 0) or 0)
            completion_tokens = int(usage.get("completion_tokens", 0) or 0)
            elapsed_ms = float(usage.get("latency_ms", 0.0) or 0.0)
            estimated_cost = (
                prompt_tokens * INPUT_USD_PER_M
                + completion_tokens * OUTPUT_USD_PER_M
            ) / 1_000_000
            total_cost += estimated_cost
            requests.append({
                "role": role,
                "model": usage.get("model") or model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "latency_ms": elapsed_ms,
                "estimated_cost_usd": estimated_cost,
            })
        with self.lock:
            self.reserved -= reservation
            self.spent += total_cost
            self.requests.extend(requests)


BUDGET = Budget()
ADAPTER_METRICS: dict[str, dict[str, Any]] = {}
CURRENT_ROLE: contextvars.ContextVar[str] = contextvars.ContextVar("tau2_benchmark_role", default="tau2_user_or_judge")
_USAGE_METER_INSTALLED = False


def credentials() -> tuple[str, str, str]:
    values = dotenv_values(ROOT.parents[1] / ".env")
    endpoint = os.getenv("AZURE_AI_ENDPOINT") or os.getenv("OPENAI_BASE_URL") or values.get("AZURE_AI_ENDPOINT") or values.get("OPENAI_BASE_URL")
    key = os.getenv("AZURE_AI_KEY") or os.getenv("OPENAI_API_KEY") or values.get("AZURE_AI_KEY") or values.get("OPENAI_API_KEY")
    model = os.getenv("AZURE_AI_MODEL") or os.getenv("OPENAI_MODEL_NAME") or values.get("AZURE_AI_MODEL") or values.get("OPENAI_MODEL_NAME")
    if not endpoint or not key or not model:
        raise RuntimeError("Set AZURE_AI_ENDPOINT, AZURE_AI_KEY, and AZURE_AI_MODEL")
    return str(endpoint).rstrip("/"), str(key), str(model)


def model_options() -> dict[str, Any]:
    return {
        "reasoning_effort": "medium",
        "max_completion_tokens": MAX_OUTPUT_TOKENS,
        "num_retries": 0,
    }


def run_async(coro):
    # τ² creates one event loop for each worker thread and closes it after the
    # task. Reuse that loop for every adapter turn: asyncio.run() would close it
    # after the first turn, breaking async HTTP clients on subsequent turns.
    try:
        running = asyncio.get_running_loop()
    except RuntimeError:
        running = None
    if running is not None:
        raise RuntimeError("τ² adapter invoked inside an active event loop")
    loop = asyncio.get_event_loop_policy().get_event_loop()
    if loop.is_closed():
        raise RuntimeError("τ² worker event loop was closed before task completion")
    return loop.run_until_complete(coro)


def message_text(message: Any) -> str:
    content = getattr(message, "content", None)
    if isinstance(content, str):
        return content
    if content is None:
        return ""
    return str(content)


def transcript(messages: list[Any]) -> str:
    lines = []
    for message in messages:
        role = getattr(message, "role", "message")
        content = message_text(message)
        if content:
            lines.append(f"{role.upper()}: {content}")
        for call in getattr(message, "tool_calls", None) or []:
            lines.append(f"{role.upper()} TOOL CALL {call.name}: {json.dumps(call.arguments, ensure_ascii=False)}")
        for item in getattr(message, "tool_messages", None) or []:
            lines.append(f"TOOL RESULT {getattr(item, 'name', '')}: {message_text(item)}")
    return "\n".join(lines)


def tool_function(tool: Any, execute):
    """Create a correctly named callable with the official tau2 parameter schema."""
    params = tool.params
    signature_params = []
    annotations = {}
    for name, info in params.model_fields.items():
        annotation = info.annotation
        annotations[name] = annotation
        default = inspect.Parameter.empty if info.is_required() else info.default
        signature_params.append(inspect.Parameter(name, inspect.Parameter.KEYWORD_ONLY, default=default, annotation=annotation))

    def invoke(**kwargs):
        return execute(tool, kwargs)

    invoke.__name__ = tool.name
    invoke.__qualname__ = tool.name
    invoke.__doc__ = tool._get_description()
    invoke.__signature__ = inspect.Signature(signature_params)
    invoke.__annotations__ = annotations | {"return": str}
    return invoke


def make_native_tool_wrappers(tools: list[Any]):
    from tau2.environment.environment import Environment

    cloned_tools = copy.deepcopy(tools)
    captured: list[dict[str, Any]] = []
    expected: list[str] = []

    def execute(tool, arguments):
        result = tool(**arguments)
        captured.append({"name": tool.name, "arguments": arguments})
        expected.append(Environment.to_json_str(result))
        return result

    functions = [tool_function(tool, execute) for tool in cloned_tools]
    return cloned_tools, functions, captured, expected


class AdapterState:
    def __init__(self, messages=None):
        self.messages = list(messages or [])
        self.cached_response: Optional[str] = None
        self.expected_tool_results: list[str] = []
        self.pending_calls: list[dict[str, Any]] = []


class FrameworkAdapter:
    """Run a framework-native agent per τ² turn; replay its calls in τ² itself."""
    framework = "base"

    def __init__(self, tools, domain_policy, llm=None, llm_args=None, **kwargs):
        from tau2.agent.base_agent import HalfDuplexAgent
        from tau2.agent.llm_agent import AGENT_INSTRUCTION, SYSTEM_PROMPT

        # Composition keeps the official agent protocol while subclasses are
        # imported before the registry factory is called.
        self.protocol = HalfDuplexAgent
        self.tools = tools
        self.domain_policy = SYSTEM_PROMPT.format(
            agent_instruction=AGENT_INSTRUCTION,
            domain_policy=domain_policy,
        )
        self.llm = llm
        self.llm_args = dict(llm_args or {})
        self.endpoint = self.llm_args.get("api_base") or os.environ.get("ISH_BENCH_ENDPOINT")
        self.api_key = self.llm_args.get("api_key") or os.environ.get("ISH_BENCH_KEY")
        self.model_name = os.environ.get("ISH_BENCH_MODEL")
        self.metrics = ADAPTER_METRICS.setdefault(self.framework, {
            "agent_wall_ms": [], "agent_model_ms": [], "agent_input_tokens": 0,
            "agent_output_tokens": 0, "tool_calls": 0, "tool_result_mismatches": 0,
        })
        self.metrics["tool_schemas"] = [
            {"name": tool.name, "description": tool._get_description(),
             "parameters": tool.params.model_json_schema()}
            for tool in tools
        ]

    def get_init_state(self, message_history=None):
        return AdapterState(message_history)

    def generate_next_message(self, message, state):
        from tau2.data_model.message import AssistantMessage, ToolCall

        state.messages.append(message)
        if state.cached_response is not None:
            actual = []
            if getattr(message, "role", None) == "tool":
                actual = [message]
            else:
                actual = getattr(message, "tool_messages", []) or []
            expected = state.expected_tool_results
            mismatch = False
            if actual and expected:
                compared = min(len(actual), len(expected))
                mismatch = any(str(actual[i].content) != expected[i] for i in range(compared))
                if mismatch:
                    self.metrics["tool_result_mismatches"] += 1
            if mismatch:
                # A failed or divergent authoritative tool result invalidates
                # the speculative native tool-loop suffix; continue from the
                # real τ² transcript and refreshed environment state.
                state.cached_response = None
                state.expected_tool_results = []
                state.pending_calls = []
            else:
                del state.expected_tool_results[:min(len(actual), len(expected))]
            if not mismatch and state.pending_calls:
                item = state.pending_calls.pop(0)
                response = AssistantMessage(
                    role="assistant",
                    tool_calls=[ToolCall(name=item["name"], arguments=item["arguments"])],
                )
                state.messages.append(response)
                return response, state
            if not mismatch:
                answer, state.cached_response = state.cached_response, None
                state.expected_tool_results = []
                response = AssistantMessage.text(answer)
                state.messages.append(response)
                return response, state

        prompt = transcript(state.messages)
        cloned, functions, captured, expected = make_native_tool_wrappers(self.tools)
        started = time.perf_counter_ns()
        role_token = CURRENT_ROLE.set("agent")
        try:
            answer, model_metrics = run_async(self.invoke_native(prompt, functions, cloned))
        finally:
            CURRENT_ROLE.reset(role_token)
        elapsed_ms = (time.perf_counter_ns() - started) / 1_000_000
        self.metrics["agent_wall_ms"].append(elapsed_ms)
        self.metrics["agent_model_ms"].extend(model_metrics.get("model_ms", []))
        self.metrics["agent_input_tokens"] += model_metrics.get("input_tokens", 0)
        self.metrics["agent_output_tokens"] += model_metrics.get("output_tokens", 0)
        self.metrics["tool_calls"] += len(captured)
        self.metrics.setdefault("trace_records", []).append(
            {"prompt": prompt, "model_trace": model_metrics, "tool_calls": captured,
             "official_messages": to_jsonable(state.messages)}
        )
        if captured:
            state.cached_response = answer
            state.expected_tool_results = expected
            state.pending_calls = captured[1:]
            response = AssistantMessage(
                role="assistant",
                tool_calls=[ToolCall(name=captured[0]["name"], arguments=captured[0]["arguments"])],
            )
        else:
            response = AssistantMessage.text(answer)
        state.messages.append(response)
        return response, state

    async def invoke_native(self, prompt, functions, cloned_tools):
        raise NotImplementedError


def install_official_usage_meter(model: str):
    """Meter τ²'s official LiteLLM user and judge calls under the same $5 cap."""
    global _USAGE_METER_INSTALLED
    if _USAGE_METER_INSTALLED:
        return
    _USAGE_METER_INSTALLED = True
    import litellm
    import tau2.utils.llm_utils as llm_utils

    original = llm_utils.completion
    original_async = litellm.acompletion

    def budgeted_completion(**kwargs):
        kwargs["api_key"] = os.environ["ISH_BENCH_KEY"]
        kwargs["extra_headers"] = {
            **(kwargs.get("extra_headers") or {}),
            "api-key": os.environ["ISH_BENCH_KEY"],
        }
        model_id = str(kwargs.get("model", model))
        serialized = json.dumps({"messages": kwargs.get("messages"), "tools": kwargs.get("tools")}, default=str)
        cap = int(kwargs.get("max_tokens") or kwargs.get("max_completion_tokens") or MAX_OUTPUT_TOKENS)
        reservation = BUDGET.reserve(len(serialized.encode("utf-8")), cap)
        start = time.perf_counter_ns()
        try:
            response = original(**kwargs)
        except Exception:
            with BUDGET.lock:
                BUDGET.reserved -= reservation
            raise
        elapsed = (time.perf_counter_ns() - start) / 1_000_000
        usage = getattr(response, "usage", None)
        in_tokens = int(getattr(usage, "prompt_tokens", 0) or 0)
        out_tokens = int(getattr(usage, "completion_tokens", 0) or 0)
        BUDGET.settle(reservation, in_tokens, out_tokens, elapsed, CURRENT_ROLE.get(), model_id,
                      trace_request=kwargs, trace_response=response)
        return response

    async def budgeted_acompletion(**kwargs):
        kwargs["api_key"] = os.environ["ISH_BENCH_KEY"]
        kwargs["extra_headers"] = {
            **(kwargs.get("extra_headers") or {}),
            "api-key": os.environ["ISH_BENCH_KEY"],
        }
        model_id = str(kwargs.get("model", model))
        serialized = json.dumps({"messages": kwargs.get("messages"), "tools": kwargs.get("tools")}, default=str)
        cap = int(kwargs.get("max_tokens") or kwargs.get("max_completion_tokens") or MAX_OUTPUT_TOKENS)
        reservation = BUDGET.reserve(len(serialized.encode("utf-8")), cap)
        start = time.perf_counter_ns()
        try:
            response = await original_async(**kwargs)
        except Exception:
            with BUDGET.lock:
                BUDGET.reserved -= reservation
            raise
        elapsed = (time.perf_counter_ns() - start) / 1_000_000
        usage = getattr(response, "usage", None)
        in_tokens = int(getattr(usage, "prompt_tokens", 0) or 0)
        out_tokens = int(getattr(usage, "completion_tokens", 0) or 0)
        BUDGET.settle(reservation, in_tokens, out_tokens, elapsed, CURRENT_ROLE.get(), model_id,
                      trace_request=kwargs, trace_response=response)
        return response

    llm_utils.completion = budgeted_completion
    litellm.completion = budgeted_completion
    litellm.acompletion = budgeted_acompletion
    llm_utils.get_response_cost = lambda response: (
        int(getattr(getattr(response, "usage", None), "prompt_tokens", 0) or 0) * INPUT_USD_PER_M
        + int(getattr(getattr(response, "usage", None), "completion_tokens", 0) or 0) * OUTPUT_USD_PER_M
    ) / 1_000_000


def framework_factory(framework: str):
    module = importlib.import_module(f"{framework}_agent")
    return module.Adapter


def official_config(framework: str, endpoint: str, key: str, model: str, run_id: str):
    from tau2.data_model.semantic_communication import (
        CommunicateScoring, SemanticCommunicateSettings,
    )
    from tau2.data_model.simulation import TextRunConfig
    from tau2.runner.presets import BenchmarkRequest, resolve_benchmark

    api_args = {
        "api_base": endpoint,
        **model_options(),
    }
    judge = SemanticCommunicateSettings(model=f"openai/{model}", model_args=api_args)
    run_root = RESULTS / framework / run_id
    template = TextRunConfig(
        agent=f"ish_tau2_{framework}",
        llm_agent=f"openai/{model}",
        llm_args_agent=api_args,
        user="user_simulator",
        llm_user=f"openai/{model}",
        llm_args_user=api_args,
        communicate_scoring=CommunicateScoring(scorer="semantic", judge=judge),
        domain="retail",
        language="en",
        num_tasks=1,
        num_trials=1,
        max_steps=30,
        max_errors=5,
        enforce_communication_protocol=True,
        max_concurrency=1,
        workers=0,
        max_retries=0,
        auto_review=False,
        review_model=f"openai/{model}",
        localize_db=True,
        log_level="ERROR",
        save_to=str((run_root / "official-run").resolve()),
    )
    request = BenchmarkRequest(
        preset="text", template=template,
        output=run_root / "official-plan",
        languages=["en"], domains=["retail"],
    )
    plan = resolve_benchmark(request)
    return plan.configs[0], plan


def patch_assertion_judge(model: str, api_args: dict[str, Any]):
    import tau2.config as config
    import tau2.evaluator.evaluator_nl_assertions as evaluator

    config.DEFAULT_LLM_NL_ASSERTIONS = f"openai/{model}"
    config.DEFAULT_LLM_NL_ASSERTIONS_ARGS = dict(api_args)
    evaluator.DEFAULT_LLM_NL_ASSERTIONS = f"openai/{model}"
    evaluator.DEFAULT_LLM_NL_ASSERTIONS_ARGS = dict(api_args)


def run_one(framework: str, endpoint: str, key: str, model: str) -> dict[str, Any]:
    from tau2.registry import registry
    from tau2.runner.batch import run_domain

    agent_class = framework_factory(framework)
    agent_name = f"ish_tau2_{framework}"
    registry.register_agent_factory(agent_class.factory, agent_name)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    config, plan = official_config(framework, endpoint, key, model, run_id)
    api_args = config.llm_args_agent
    patch_assertion_judge(model, api_args)
    os.environ["ISH_BENCH_ENDPOINT"] = endpoint
    os.environ["ISH_BENCH_KEY"] = key
    os.environ["ISH_BENCH_MODEL"] = model
    os.environ["OPENAI_BASE_URL"] = endpoint
    os.environ["OPENAI_API_KEY"] = key
    install_official_usage_meter(f"openai/{model}")
    # τ²-bench routes GPT-5-family names through LiteLLM's Responses bridge.
    # The shared Azure endpoint and competing native adapters use Chat Completions,
    # so pin τ²'s user/judge route to that same OpenAI-compatible surface.
    import tau2.utils.llm_utils as llm_utils
    llm_utils._openai_responses_bridge_model = lambda name: name
    before = len(BUDGET.requests)
    started = time.perf_counter_ns()
    results = run_domain(config)
    redact_result_artifacts()
    elapsed_ms = (time.perf_counter_ns() - started) / 1_000_000
    simulation = results.simulations[0]
    metrics = ADAPTER_METRICS.get(framework, {})
    usage = BUDGET.requests[before:]
    user_and_judge = [item for item in usage if item["role"] != "agent"]
    budget_agent_calls = [item for item in usage if item["role"] == "agent"]
    run_spend = sum(item["estimated_cost_usd"] for item in usage)
    agent_model_ms = [item["latency_ms"] for item in budget_agent_calls] or list(metrics.get("agent_model_ms", []))
    agent_input = sum(item["prompt_tokens"] for item in budget_agent_calls) or metrics.get("agent_input_tokens", 0)
    agent_output = sum(item["completion_tokens"] for item in budget_agent_calls) or metrics.get("agent_output_tokens", 0)
    trace_path = save_attempt_trace(
        root=ROOT, suite="tau2_official", framework=framework,
        sample_id=f"{simulation.task_id}-{run_id}",
        config={"model": model, "endpoint": endpoint, "reasoning_effort": "medium",
                "temperature": None, "max_model_calls": MAX_NATIVE_MODEL_CALLS,
                "max_output_tokens": MAX_OUTPUT_TOKENS, "timeout_seconds": AGENT_TIMEOUT_SECONDS,
                "retry_attempts": 0, "system_prompt": getattr(config, "domain_policy", None),
                "tool_schemas": to_jsonable(metrics.get("tool_schemas", [])),
                "tau2_commit": TAU2_COMMIT, "task_ids": config.task_ids},
        result={"official_result": to_jsonable(simulation),
                "official_run_results": to_jsonable(results),
                "native_interactions": to_jsonable(metrics.get("trace_records", [])),
                "framework_model_requests": to_jsonable(budget_agent_calls),
                "user_and_judge_requests": to_jsonable(user_and_judge)},
    )
    action_breakdown = simulation.reward_info.partial_action_reward if simulation.reward_info else None
    action_total = (action_breakdown or {}).get("total") or {}
    return {
        "framework": framework,
        "trace_path": trace_path,
        "task_id": simulation.task_id,
        "released_task_ids": config.task_ids,
        "task_sample_only": True,
        "official_reward": simulation.reward_info.reward if simulation.reward_info else None,
        "action_correct": action_total.get("correct"),
        "action_count": action_total.get("count"),
        "action_accuracy": action_total.get("proportion"),
        "database_match": simulation.reward_info.db_check.db_match if simulation.reward_info and simulation.reward_info.db_check else None,
        "termination_reason": str(simulation.termination_reason),
        "simulation_duration_ms": simulation.duration * 1000,
        "harness_invocation_wall_ms": elapsed_ms,
        "agent_turn_wall_ms": metrics.get("agent_wall_ms", []),
        "agent_model_latency_ms": agent_model_ms,
        "agent_python_or_runtime_ms": max(0.0, sum(metrics.get("agent_wall_ms", [])) - sum(agent_model_ms)),
        "agent_input_tokens": agent_input,
        "agent_output_tokens": agent_output,
        "agent_total_tokens": agent_input + agent_output,
        "agent_tool_calls": metrics.get("tool_calls", 0),
        "tool_result_mismatches": metrics.get("tool_result_mismatches", 0),
        "tau2_user_and_judge_requests": user_and_judge,
        "framework_model_requests": budget_agent_calls,
        "total_tracked_input_tokens": sum(item["prompt_tokens"] for item in usage) + (metrics.get("agent_input_tokens", 0) if not budget_agent_calls else 0),
        "total_tracked_output_tokens": sum(item["completion_tokens"] for item in usage) + (metrics.get("agent_output_tokens", 0) if not budget_agent_calls else 0),
        "total_estimated_spend_usd": run_spend,
        "campaign_cumulative_spend_usd": BUDGET.spent,
        "spend_cap_usd": MAX_ESTIMATED_USD,
        "tau2_bench_commit": TAU2_COMMIT,
        "tau2_bench_preset": "text-v1",
        "language": "en",
        "domain": "retail",
        "inference_model": model,
        "agent_user_judge_models_match_configured_model": True,
        "official_default_models_overridden": True,
        "model_api_route": "OpenAI-compatible Responses API for every framework agent; Chat Completions (LiteLLM) for the τ² user and judges",
        "classification": "official task and evaluator sample using the configured model; not leaderboard score",
        "simulation_path": str(config.save_to),
        "run_id": run_id,
        "scored_manifest_revision": plan.frame.revision if hasattr(plan, "frame") else None,
        "runner_error": str(simulation.info) if simulation.reward_info is None and simulation.info else None,
    }


def redact_result_artifacts() -> None:
    """Defensively redact credential-shaped fields from τ² serialized results."""
    def scrub(value):
        changed = False
        if isinstance(value, dict):
            for key, item in list(value.items()):
                if key.lower().replace("-", "_") in {"api_key", "authorization"}:
                    value[key] = "[REDACTED]"
                    changed = True
                else:
                    changed = scrub(item) or changed
        elif isinstance(value, list):
            for item in value:
                changed = scrub(item) or changed
        return changed

    for path in RESULTS.rglob("*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if scrub(data):
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False, default=str), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--framework", choices=FRAMEWORKS)
    args = parser.parse_args()
    if not os.environ.get("TAU2_DATA_DIR"):
        raise RuntimeError(
            "Set TAU2_DATA_DIR to the official tau2-bench checkout's data directory; "
            "the benchmark's released manifest and frozen task assets are required."
        )
    official_checkout = Path(os.environ["TAU2_DATA_DIR"]).expanduser().resolve().parent
    if (official_checkout / ".git").exists():
        os.chdir(official_checkout)
    endpoint, key, model = credentials()
    selected = [args.framework] if args.framework else list(FRAMEWORKS)
    manifest = {
        "benchmark": "τ²-bench official text-v1",
        "classification": "official tasks/evaluator; selected task sample and configured model",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "endpoint_host": endpoint.split("/")[2],
        "model": model,
        "task_selection": "first frozen English retail task from official text-v1 manifest",
        "max_estimated_spend_usd": MAX_ESTIMATED_USD,
        "parity_policy": PARITY_POLICY,
        "superseded_run_ids": [
            "20261107T002011",
            "20261107T004957",
            "20261107T005022",
            "20261107T005046",
            "20261107T005112",
        ],
        "pricing_assumption": {"input_usd_per_million": INPUT_USD_PER_M, "output_usd_per_million": OUTPUT_USD_PER_M},
        "temperature": None,
        "reasoning_effort": "medium",
        "results": [],
    }
    for framework in selected:
        print(f"Running official τ² text-v1 sample: {framework}", flush=True)
        try:
            result = run_one(framework, endpoint, key, model)
        except Exception as exc:
            trace_path = save_attempt_trace(
                root=ROOT, suite="tau2_official", framework=framework,
                sample_id=f"runner-error-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')}",
                config={"model": model, "endpoint": endpoint,
                        "reasoning_effort": "medium", "temperature": None,
                        "max_model_calls": MAX_NATIVE_MODEL_CALLS,
                        "max_output_tokens": MAX_OUTPUT_TOKENS,
                        "timeout_seconds": AGENT_TIMEOUT_SECONDS,
                        "retry_attempts": 0, "tau2_commit": TAU2_COMMIT},
                result={"error": f"{type(exc).__name__}: {exc}",
                        "tracked_spend_to_failure_usd": BUDGET.spent,
                        "partial_requests": to_jsonable(BUDGET.requests)},
            )
            result = {
                "framework": framework,
                "trace_path": trace_path,
                "status": "runner_exception",
                "error": f"{type(exc).__name__}: {exc}",
                "tracked_spend_to_failure_usd": BUDGET.spent,
            }
        manifest["results"].append(result)
        if BUDGET.spent > MAX_ESTIMATED_USD:
            raise RuntimeError("Tracked spend exceeded the $5 cap")
        out = RESULTS / "latest.json"
        out.write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
        print(json.dumps(result, indent=2, default=str), flush=True)
        write_results_summary(manifest)
    (RESULTS / "latest.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
    write_results_summary(manifest)


def write_results_summary(manifest: dict[str, Any]) -> None:
    results = [item for item in manifest["results"] if item.get("official_reward") is not None]
    campaign_spend = sum(
        float(item.get("total_estimated_spend_usd", 0) or 0)
        for item in manifest["results"]
    )
    def metric_value(item, metric):
        if metric == "agent_wall":
            return sum(item.get("agent_turn_wall_ms", []))
        if metric == "agent_model":
            return sum(item.get("agent_model_latency_ms", []))
        if metric == "agent_runtime":
            return item.get("agent_python_or_runtime_ms", 0)
        return item.get("agent_total_tokens")

    def rank_map(metric):
        ordered = sorted(results, key=lambda item: (metric_value(item, metric), item["framework"]))
        ranks = {}
        previous = object()
        previous_rank = 0
        for position, item in enumerate(ordered, 1):
            value = metric_value(item, metric)
            if value != previous:
                previous_rank = position
                previous = value
            ranks[item["framework"]] = previous_rank
        return ranks

    ranks = {
        metric: rank_map(metric)
        for metric in ("agent_tokens", "agent_wall", "agent_model", "agent_runtime")
    }
    lines = [
        "# Official τ²-bench sample results",
        "",
        "Official evaluator on one frozen English retail `text-v1` task (task 6). This is a task sample using the configured model, not a τ² leaderboard score.",
        "",
        "| Framework | Official reward | Actions | Action accuracy | DB match | Agent tokens (in/out) | Token rank | Model requests | Agent wall ms | Wall rank | Agent model ms | Model rank | Agent runtime ms | Runtime rank | Estimated spend USD |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in manifest["results"]:
        if item.get("official_reward") is None:
            lines.append(f"| {item['framework']} | failed | — | — | — | — | — | — | — | — | — | — | — | — | {item.get('tracked_spend_to_failure_usd', 0):.6f} |")
            continue
        actions = f"{item.get('action_correct')}/{item.get('action_count')}" if item.get("action_count") is not None else "—"
        accuracy = "—" if item.get("action_accuracy") is None else f"{100 * item['action_accuracy']:.1f}%"
        lines.append(
            f"| {item['framework']} | {item['official_reward']:.3f} | {actions} | {accuracy} | {item.get('database_match')} | "
            f"{item.get('agent_input_tokens', 0)}/{item.get('agent_output_tokens', 0)} | {ranks['agent_tokens'].get(item['framework'], '—')} | {len(item.get('framework_model_requests', []))} | "
            f"{sum(item.get('agent_turn_wall_ms', [])):.1f} | {ranks['agent_wall'].get(item['framework'], '—')} | {sum(item.get('agent_model_latency_ms', [])):.1f} | {ranks['agent_model'].get(item['framework'], '—')} | "
            f"{item.get('agent_python_or_runtime_ms', 0):.1f} | {ranks['agent_runtime'].get(item['framework'], '—')} | {item.get('total_estimated_spend_usd', 0):.6f} |"
        )
    # Runs recorded without per-request metering (ADK before it was metered) left the agent's own
    # tokens out of the estimated spend and the spend cap.
    unmetered = [item["framework"] for item in manifest["results"]
                 if item.get("official_reward") is not None and not item.get("framework_model_requests")]
    if unmetered:
        lines.extend(["", f"Spend caveat: the saved estimated spend for `{', '.join(unmetered)}` (and the sample total) excludes the agent's own tokens; its model requests were not metered in this recorded run, so it shows 0 requests. It covers the τ² user and judge calls only. The agent token columns are complete."])
    lines.extend(["", "## Best observed values (one task; not winners)", ""])
    if not results:
        lines.append("No scored framework runs yet.")
    else:
        winner_metrics = [
            ("Official reward", "official_reward", max),
            ("Action accuracy", "action_accuracy", max),
            ("Agent token count", "agent_total_tokens", min),
            ("Agent wall latency", "agent_turn_wall_ms", lambda values: min(values)),
            ("Agent model latency", "agent_model_latency_ms", lambda values: min(values)),
            ("Agent runtime overhead", "agent_python_or_runtime_ms", min),
        ]
        for label, key, chooser in winner_metrics:
            def value(item):
                raw = item.get(key)
                if key in {"agent_turn_wall_ms", "agent_model_latency_ms"}:
                    return sum(raw or [])
                return raw
            available = [item for item in results if value(item) is not None]
            if not available:
                lines.append(f"- {label}: unavailable")
                continue
            best = chooser([value(item) for item in available])
            names = [item["framework"] for item in available if value(item) == best]
            lines.append(f"- {label}: {', '.join(names)} ({best:.3f})")
    lines.extend([
        "",
        f"Provenance: τ²-bench commit `{TAU2_COMMIT}`, released preset `text-v1`, `en/retail`, configured model `{manifest['model']}`, official τ² simulator and scorer. The official half-duplex runner receives one action per adapter response; each adapter uses its framework-native tool loop and τ²'s same agent instruction.",
        f"Spend cap: ${MAX_ESTIMATED_USD:.2f}. Estimated rates: ${INPUT_USD_PER_M:.2f}/M input and ${OUTPUT_USD_PER_M:.2f}/M output; not provider billing. This sample's estimated spend: ${campaign_spend:.6f}.",
        "Parity limits: all frameworks use the same τ² tool schemas; every framework agent uses the Azure Responses API (the τ² user and judges use Chat Completions), with medium reasoning effort, stateless `store=false`, no explicit temperature, 12 model calls per agent turn, 1,024 output tokens per call, zero retries, and a 180-second timeout. Function tools execute locally. DeepAgents native internal tools remain enabled and are not counted as τ² domain actions; they are part of the framework behavior under evaluation. There is no framework-specific total-token or cost cap; the $5 estimated-spend cap is shared by the campaign.",
        "Run-specific τ² artifacts are written under framework/run_id directories; the campaign-level latest manifest is updated on each run.",
        "The sample is too small for a statistically supported framework winner.",
        "",
    ])
    (RESULTS / "README.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
