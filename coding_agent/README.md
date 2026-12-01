# Coding agent

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Inspect, minimally edit, and test a small Python codebase.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_agent.py` file builds that framework’s native agent. Framework coverage: ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK.

Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the package named `ish` on PyPI is unrelated), then install dependencies and the wheel:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean token usage, wall time, and residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,629.8** | 5,498.6 | 47.5 |
| ISh Blackboard | 4,013.2 | 7,558.6 | 🟩 **25.0** |
| LangChain ReAct | 2,161.2 | 7,058.9 | 420.0 |
| DeepAgents | 10,630.2 | 5,997.7 | 107.8 |
| Google ADK | 1,734.0 | 6,232.3 | 218.7 |


### How to interpret these means

Each value averages four repetitions of the same small code-editing task. Use the correctness and test-pass fields in the result reports to establish whether a run solved the task; token and time means describe resource use, not answer quality. Wall time includes model waits, while residual is wall time minus model-call time and still includes tool work and framework overhead.
<!-- latest-mean-metrics:end -->
