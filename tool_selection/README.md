# Tool selection and stateful tool use

This is a custom live harness comparison, **not an official BFCL score**. It compares ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google ADK against the same hosted model, prompts, typed tool fixtures, decoys, and deterministic grader.

The three workloads cover multi-tool selection, typed arguments with irrelevant tools, and a three-turn inventory reservation with confirmation and stateful side effects. The stateful grader verifies that no reservation occurs before confirmation, exactly one occurs afterward, and later status is fetched from the updated state.

`run.py` owns shared prompts, model settings, fixtures, scoring, metrics, and result writing. Each sibling `*_agent.py` builds the corresponding framework-native agent. DeepAgents default filesystem, shell, planning, and subagent capabilities remain enabled as native framework features. The same fixture tools are passed to each adapter; DeepAgents may also use its documented built-ins.

The `results/` files contain the latest live four-repetition run for all three workloads using `<BENCHMARK_MODEL>`, including each framework's metrics and the comparison table. The table reports correctness, input/output/total tokens, wall/model/framework latency, ranks, and statistical winners. Regenerate with live API credentials using the command below; the runner intentionally requires live model calls.

Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the package named `ish` on PyPI is unrelated), then install dependencies and the wheel:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
```

Configure `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in this module's `.env` or the process environment. To load the repository root `.env` explicitly, run `uv run --no-sync --env-file ../../.env python run.py`; with a module `.env` or exported variables, use `uv run --no-sync python run.py`. The runner uses the model configured through `AZURE_AI_MODEL` or `OPENAI_MODEL_NAME` without pinning a model name. Results are written under `results/`, including per-framework reports and `COMPARISON.md`. Each workload runs four repetitions by default. Tables report means and bootstrap confidence intervals; small samples can correctly produce “no clear winner.”

The compatibility identifier `langchain_react` in scripts/results refers to LangChain's current `create_agent` API; it is not a separate official ReAct class.

<!-- latest-mean-metrics:start -->
## Latest mean token usage, wall time, and residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest live run; means are across four repetitions per framework and workload.

### Tool Selection

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **807.8** | 2,328.2 | 🟩 **3.6** |
| ISh Blackboard | 938.0 | 2,893.8 | 14.5 |
| LangChain ReAct | 818.2 | 2,438.0 | 10.4 |
| DeepAgents | 4,706.8 | 4,071.3 | 141.9 |
| Google ADK | 917.8 | 2,967.0 | 261.1 |

### Irrelevant Typed Argument

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 599.5 | 2,118.5 | 🟩 **3.5** |
| ISh Blackboard | 725.0 | 3,247.6 | 4.7 |
| LangChain ReAct | 🟩 **598.2** | 2,689.7 | 13.5 |
| DeepAgents | 4,481.0 | 4,494.2 | 41.1 |
| Google ADK | 701.8 | 2,430.3 | 12.5 |

### Multi-turn Inventory Action

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 4,613.2 | 8,900.2 | 🟩 **16.8** |
| ISh Blackboard | 5,063.8 | 10,926.9 | 17.8 |
| LangChain ReAct | 🟩 **4,585.0** | 9,189.5 | 62.3 |
| DeepAgents | 18,128.2 | 9,689.1 | 105.9 |
| Google ADK | 4,712.8 | 9,642.3 | 55.0 |


### How to interpret these means

The three workloads are scored separately; do not combine their rows into one overall winner. Each value averages four repetitions for that workload. Correctness is essential, especially for the inventory task where the grader checks confirmation order and resulting state. Wall time includes model and tool waits; residual is the portion remaining after model time is subtracted, not pure framework runtime.
<!-- latest-mean-metrics:end -->
