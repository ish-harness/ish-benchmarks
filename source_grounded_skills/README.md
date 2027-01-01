# Source grounded skills

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 8-request cap per agent turn.

This is a custom internal workload, not an official benchmark leaderboard.

Retrieve relevant skills, ignore decoys, and ground answers in skill files.

`run.py` owns the shared prompts, model settings, fixtures, grading, measurements, and result writing. Each `*_agent.py` file builds that framework’s native agent. Framework coverage: ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK.

DeepAgents receives the shared skill catalog through `create_deep_agent(skills=...)` and its native skills middleware. The benchmark does not add custom skill-list or skill-read tools to DeepAgents; its filesystem backend is rooted at a per-run copy of the same fixture catalog for isolation. The callbacks that record skill reads are measurement only.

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
| ISh | 🟩 **4,128.8** | 5,446.8 | 23.2 |
| ISh Blackboard | 4,977.0 | 5,460.5 | 17.3 |
| LangChain ReAct | 5,762.8 | 7,715.4 | 333.9 |
| DeepAgents | 11,007.5 | 6,675.8 | 164.7 |
| Google ADK | 7,362.0 | 7,612.1 | 531.2 |


### How to interpret these means

Each value averages four repetitions. Token and time means measure resource use for finding relevant skills and answering from their sources; they do not establish that an answer is grounded or correct. Consult the per-framework reports for correctness and skill-read evidence. Wall time includes model waits; residual subtracts model-call time and includes non-model work.
<!-- latest-mean-metrics:end -->
