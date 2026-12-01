# Official τ²-bench text-v1 sample

This module uses τ²-bench's released `text-v1` manifest, frozen English retail
task IDs, official user simulator, and official evaluator. It runs the same
official task sample with ISH, ISH with Blackboard, LangChain `create_agent`, DeepAgents, and Google
ADK. It does not label the one-task-per-framework sample as a leaderboard
result. τ²-bench's full text-v1 matrix has 900 task calls at one trial.
Each framework receives the same τ² domain tools and policy. Domain tool calls are replayed one call at a time through τ²'s environment, matching the benchmark's half-duplex protocol. DeepAgents' native internal tools remain enabled as framework behavior; only τ² domain actions enter the official environment scorer.
All frameworks receive τ²'s same agent instruction and policy, and each native
tool loop has a 12-model-call limit per user turn.

The user's live-model constraint is honored: agent, simulated customer, semantic
communication judge, and natural-language assertion judge are all routed to the
configured benchmark deployment. The model adapter route is pinned to OpenAI-compatible
Chat Completions for every framework, including τ²'s user and judges. This differs from τ²-bench's published default
model matrix. Each manifest records that deviation, the released task IDs, the
upstream τ²-bench commit, token usage, cost estimate, end-to-end agent wall time,
agent model time, and official reward. A conservative $5 preflight cost budget
blocks calls before they are sent.

Set `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in the repository
`.env` or process environment. The runner accepts any configured OpenAI-compatible model. Set
`TAU2_DATA_DIR` to the `data/` directory from the pinned tau2-bench checkout
(the released manifest resolver checks its frozen data pins). Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the
package named `ish` on PyPI is unrelated) and install it into this module's
environment before running:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync --python 3.12
uv pip install --python .venv/bin/python "$ISH_WHEEL"
TAU2_DATA_DIR=/path/to/tau2-bench/data uv run --no-sync --python 3.12 --env-file ../../.env python run.py
```

Use `--framework ish|langchain|deepagents|adk` to run one adapter; omit it to run
all four sequentially. Results, official τ² simulation data, and usage manifests
stay in `results/`.

<!-- latest-mean-metrics:start -->
## Latest mean token usage, wall time, and residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest selected task sample; one observation per framework. Wall time sums agent-turn durations; residual subtracts summed agent model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 50,285 | 16,123.0 | 73.7 |
| ISh Blackboard | 53,669 | 19,812.4 | 🟩 **26.4** |
| LangChain | 69,678 | 16,831.7 | 622.3 |
| DeepAgents | 88,180 | 15,388.0 | 167.1 |
| Google ADK | 🟩 **40,164** | 15,505.2 | 540.3 |


### How to interpret these results

This is one selected task per framework, so the displayed values are single observations, not meaningful averages or a leaderboard comparison. Interpret token and time values alongside official reward, action accuracy, and database match. Agent wall time is the sum of agent-turn durations; residual subtracts summed agent model-call latency. The sample is too small to support broad conclusions.
<!-- latest-mean-metrics:end -->
