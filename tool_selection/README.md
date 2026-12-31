# Tool selection, stateful use

This is a custom live harness comparison, **not an official BFCL score**. It compares ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK against the same hosted model, prompts, typed tool fixtures, decoys, and deterministic grader.

The three workloads cover multi-tool selection, typed arguments with irrelevant tools, and a three-turn inventory reservation with confirmation and stateful side effects. The stateful grader verifies that no reservation occurs before confirmation, exactly one occurs afterward, and later status is fetched from the updated state.

`run.py` owns shared prompts, model settings, fixtures, scoring, metrics, and result writing. Each sibling `*_agent.py` builds the corresponding framework-native agent. DeepAgents default filesystem, shell, planning, and subagent capabilities remain enabled as native framework features. The same fixture tools are passed to each adapter; DeepAgents may also use its documented built-ins.

The `results/` files contain the latest live four-repetition run for all three workloads using `<BENCHMARK_MODEL>`, including each framework's metrics and the comparison table. The table reports correctness, input/output/total tokens, wall/model/framework latency, ranks, and statistical winners. Regenerate with live API credentials using the command below; the runner intentionally requires live model calls.

ISH is installed separately from PyPI as `ish-harness==0.2.1` (import name `ish`; the pre-release `ish` 0.1.0 must not be installed):

```sh
uv sync --frozen --python 3.13
uv pip install --python .venv/bin/python ish-harness==0.2.1
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. The runner uses the model configured through `AZURE_AI_MODEL` or `OPENAI_MODEL_NAME` without pinning a model name. Results are written under `results/`, including per-framework reports and `COMPARISON.md`. Each workload runs four repetitions by default. Tables report means and bootstrap confidence intervals; small samples can correctly produce “no clear winner.”

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Latest live run; means are across four repetitions per framework and workload.

### Tool Selection

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 821.0 | 2,028.4 | 🟩 **8.6** |
| ISh Blackboard | 1,744.2 | 2,427.8 | 17.3 |
| LangChain ReAct | 823.8 | 2,317.7 | 19.1 |
| DeepAgents | 4,704.5 | 3,145.0 | 423.0 |
| Google ADK | 918.2 | 3,378.4 | 789.0 |

### Irrelevant Typed Argument

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 605.5 | 2,204.6 | 7.4 |
| ISh Blackboard | 1,518.5 | 2,039.2 | 8.9 |
| LangChain ReAct | 🟩 **596.0** | 2,375.9 | 17.7 |
| DeepAgents | 4,482.5 | 2,271.7 | 47.5 |
| Google ADK | 703.5 | 2,396.8 | 24.6 |

### Multi-turn Inventory Action

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 4,915.5 | 9,647.6 | 27.4 |
| ISh Blackboard | 8,110.2 | 8,411.1 | 31.6 |
| LangChain ReAct | 4,639.8 | 8,485.1 | 43.5 |
| DeepAgents | 18,079.8 | 10,693.6 | 124.7 |
| Google ADK | 4,713.5 | 8,817.1 | 70.3 |


### How to interpret these means

The three workloads are scored separately; do not combine their rows into one overall winner. Each value averages four repetitions for that workload. Correctness is essential, especially for the inventory task where the grader checks confirmation order and resulting state. Wall time includes model and tool waits; residual is the portion remaining after model time is subtracted, not pure framework runtime.
<!-- latest-mean-metrics:end -->
