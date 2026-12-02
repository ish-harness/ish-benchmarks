# Workflow engines

This is a custom internal workload, not an official benchmark leaderboard.

Compare native dependency workflows with identical task prompts and fixtures.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_workflow.py` file builds the native workflow for its framework. Framework coverage: ISH Workflow, ISH Workflow with Blackboard, LangGraph StateGraph, and Google ADK Workflow. The Blackboard condition receives the same workflow tasks and model controls; it has no preloaded context.

All workflows use the same model endpoint, medium reasoning effort, omitted temperature, 1,024-token output ceiling, zero retries, 180-second request timeout, and nine-call ceiling per workflow. The workflow structures remain framework-native; stage task text is supplied as user input and each adapter receives the exact shared system instruction.

Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the package named `ish` on PyPI is unrelated), then install dependencies and the wheel:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,109.5** | 7,443.7 | 🟩 **8.0** |
| ISh Blackboard | 3,899.0 | 8,083.2 | 9.0 |
| Google ADK | 1,144.0 | 6,357.9 | 26.4 |
| LangGraph | 1,367.5 | 7,268.5 | 18.4 |


### How to interpret these means

Each value averages four executions of this staged workflow. Read correctness together with token and time use; the table does not measure general framework quality. Wall time includes model waits. Residual subtracts model-call time and reflects the remaining workflow, framework, and tool work.
<!-- latest-mean-metrics:end -->
