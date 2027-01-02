# Coding agent

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Inspect, minimally edit, and test a small Python codebase.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_agent.py` file builds that framework’s native agent. Framework coverage: ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK.

The ISH adapter uses the Python SDK with the benchmark's custom host-provided tools; the public Rust `ish` task runner is not used and is not a drop-in for this workload's callback contract. A leaderboard or alternate harness integration would need an adapter that preserves these same tasks, tools, and scoring protocol.

ISH is installed separately from PyPI as `ish-harness==0.2.3` (import name `ish`; the pre-release `ish` 0.1.0 must not be installed):

```sh
uv sync --frozen --python 3.13
uv pip install --python .venv/bin/python ish-harness==0.2.3
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 1,957.8 | 5,602.2 | 47.6 |
| ISh Blackboard | 4,136.2 | 5,117.1 | 42.3 |
| LangChain ReAct | 2,168.0 | 8,061.4 | 831.0 |
| DeepAgents | 10,034.2 | 6,383.9 | 141.1 |
| Google ADK | 1,916.8 | 7,743.1 | 573.2 |


### How to interpret these means

Each value averages four repetitions of the same small code-editing task. Use the correctness and test-pass fields in the result reports to establish whether a run solved the task; token and time means describe resource use, not answer quality. Wall time is timed around the adapter's execution and includes model waits (and any setup performed inside that execution); model time sums reported provider-call latencies. Residual is wall time minus model-call time and includes tool work and framework overhead; it is not pure framework CPU time.
<!-- latest-mean-metrics:end -->
