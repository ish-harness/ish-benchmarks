# Independent tool fanout

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Parallel retrieval of independent service signals.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_agent.py` file builds that framework’s native agent. Framework coverage: ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK.

ISH is installed separately from PyPI as `ish-harness==0.2.1` (import name `ish`; the pre-release `ish` 0.1.0 must not be installed):

```sh
uv sync --frozen --python 3.13
uv pip install --python .venv/bin/python ish-harness==0.2.1
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 620.8 | 3,080.5 | 167.5 |
| ISh Blackboard | 1,553.5 | 2,671.8 | 173.7 |
| LangChain ReAct | 623.8 | 2,914.2 | 176.4 |
| DeepAgents | 4,506.5 | 3,382.1 | 574.5 |
| Google ADK | 687.5 | 3,217.7 | 500.9 |


### How to interpret these means

Each value averages four repetitions of the three-signal retrieval task. A lower wall time means the complete task finished sooner, including model and tool waits. Residual is the non-model portion of wall time; it includes tool execution as well as framework scheduling, so it is not a pure scheduler benchmark. Correctness and observed tool overlap are reported separately.
<!-- latest-mean-metrics:end -->
