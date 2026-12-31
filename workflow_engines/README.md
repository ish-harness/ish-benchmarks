# Workflow engines

This is a custom internal workload, not an official benchmark leaderboard.

Compare native dependency workflows with identical task prompts and fixtures.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_workflow.py` file builds the native workflow for its framework. Framework coverage: ISH Workflow, ISH Workflow with Blackboard, LangGraph StateGraph, and Google ADK Workflow. The Blackboard condition receives the same workflow tasks and model controls; it has no preloaded context.

All workflows use the same model endpoint, medium reasoning effort, omitted temperature, 1,024-token output ceiling, zero retries, 180-second request timeout, and nine-call ceiling per workflow. The workflow structures remain framework-native; stage task text is supplied as user input and each adapter receives the exact shared system instruction.

ISH is installed separately from PyPI as `ish-harness==0.2.1` (import name `ish`; the pre-release `ish` 0.1.0 must not be installed):

```sh
uv sync --frozen --python 3.13
uv pip install --python .venv/bin/python ish-harness==0.2.1
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,128.8** | 6,151.1 | 25.6 |
| ISh Blackboard | 4,132.8 | 6,968.2 | 23.9 |
| Google ADK | 1,145.2 | 6,473.4 | 83.0 |
| LangGraph | 1,383.2 | 7,585.2 | 17.6 |


### How to interpret these means

Each value averages four executions of this staged workflow. Read correctness together with token and time use; the table does not measure general framework quality. Wall time includes model waits. Residual subtracts model-call time and reflects the remaining workflow, framework, and tool work.
<!-- latest-mean-metrics:end -->
