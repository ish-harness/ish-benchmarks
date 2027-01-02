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
configured benchmark deployment. Every framework agent
uses the OpenAI-compatible Responses API; τ²'s user simulator and judges use Chat
Completions through LiteLLM. This differs from τ²-bench's published default
model matrix. Each manifest records that deviation, the released task IDs, the
upstream τ²-bench commit, token usage, cost estimate, end-to-end agent wall time,
agent model time, and official reward. A conservative $5 preflight cost budget
blocks calls before they are sent.

Set `AZURE_AI_ENDPOINT`, `AZURE_AI_KEY`, and `AZURE_AI_MODEL` in the repository
`.env` or process environment. The runner accepts any configured OpenAI-compatible model. Set
`TAU2_DATA_DIR` to the `data/` directory from the pinned tau2-bench checkout
(the released manifest resolver checks its frozen data pins). Install the published `ish-harness` 0.2.1 package (import name `ish`) into this module's
environment before running:

```sh
uv sync --frozen --python 3.12
uv pip install --python .venv/bin/python ish-harness==0.2.3
TAU2_DATA_DIR=/path/to/tau2-bench/data uv run --no-sync --python 3.12 --env-file ../../.env python run.py
```

Use `--framework ish|ish_blackboard|langchain|deepagents|adk` to run one adapter; omit it to run
all five sequentially. Results, official τ² simulation data, and usage manifests
stay in `results/`.

The saved Google ADK estimated spend excludes the agent's own tokens: that run
was recorded before the ADK adapter was metered (it is metered now; the sample
was not rerun). Its token, latency and reward values are unaffected.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

One task per framework, so no winner is marked.

Latest selected task sample; one observation per framework. Wall time sums agent-turn durations; residual subtracts summed agent model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 51,377 | 14,425.7 | 215.6 |
| ISh Blackboard | 55,750 | 13,790.0 | 66.2 |
| LangChain | 58,187 | 16,436.2 | 1,285.5 |
| DeepAgents | 94,733 | 18,954.4 | 345.3 |
| Google ADK | 40,020 | 16,869.6 | 1,267.5 |


### How to interpret these results

This is one selected task per framework, so the displayed values are single observations, not meaningful averages or a leaderboard comparison. Interpret token and time values alongside official reward, action accuracy, and database match. Agent wall time is the sum of agent-turn durations; residual subtracts summed agent model-call latency. The sample is too small to support broad conclusions.
<!-- latest-mean-metrics:end -->
