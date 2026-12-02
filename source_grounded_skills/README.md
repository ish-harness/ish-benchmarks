# Source grounded skills

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Retrieve relevant skills, ignore decoys, and ground answers in skill files.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_agent.py` file builds that framework’s native agent. Framework coverage: ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK.

DeepAgents receives the shared skill catalog through `create_deep_agent(skills=...)` and its native skills middleware. The benchmark does not add custom skill-list or skill-read tools to DeepAgents; its filesystem backend is rooted at a per-run copy of the same fixture catalog for isolation. The callbacks that record skill reads are measurement only.

Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the package named `ish` on PyPI is unrelated), then install dependencies and the wheel:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. Results are written under `results/`.

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **4,171.5** | 5,715.3 | 79.5 |
| ISh Blackboard | 4,984.5 | 5,733.8 | 🟩 **17.8** |
| LangChain ReAct | 5,812.2 | 8,376.2 | 156.8 |
| DeepAgents | 11,052.2 | 7,236.7 | 133.4 |
| Google ADK | 7,334.8 | 7,839.2 | 148.0 |


### How to interpret these means

Each value averages four repetitions. Token and time means measure resource use for finding relevant skills and answering from their sources; they do not establish that an answer is grounded or correct. Consult the per-framework reports for correctness and skill-read evidence. Wall time includes model waits; residual subtracts model-call time and includes non-model work.
<!-- latest-mean-metrics:end -->
