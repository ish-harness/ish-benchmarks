# Independent tool fanout

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Parallel retrieval of independent service signals.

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
| ISh | 630.2 | 2,832.9 | 🟩 **157.3** |
| ISh Blackboard | 742.0 | 2,992.2 | 481.1 |
| LangChain ReAct | 🟩 **620.0** | 2,686.8 | 165.1 |
| DeepAgents | 4,508.8 | 3,984.7 | 406.1 |
| Google ADK | 687.5 | 3,332.1 | 185.2 |


### How to interpret these means

Each value averages four repetitions of the three-signal retrieval task. A lower wall time means the complete task finished sooner, including model and tool waits. Residual is the non-model portion of wall time; it includes tool execution as well as framework scheduling, so it is not a pure scheduler benchmark. Correctness and observed tool overlap are reported separately.
<!-- latest-mean-metrics:end -->
