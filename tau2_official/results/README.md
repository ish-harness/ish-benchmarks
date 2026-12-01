# Official τ²-bench sample results

Official evaluator on one frozen English retail `text-v1` task (task 6). This is a task sample with the same configured model for the agent, user simulator, and judge, not a τ² leaderboard score.

| Framework | Official reward | Actions | Action accuracy | DB match | Agent tokens (in/out) | Token rank | Model requests | Agent wall ms | Wall rank | Agent model ms | Model rank | Agent runtime ms | Runtime rank | Estimated spend USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ish | 1.000 | 6/6 | 100.0% | True | 49230/1055 | 2 | 10 | 16123.0 | 3 | 16049.3 | 3 | 73.7 | 2 | 0.012395 |
| ish_blackboard | 1.000 | 6/6 | 100.0% | True | 52738/931 | 3 | 10 | 19812.4 | 5 | 19786.0 | 5 | 26.4 | 1 | 0.012933 |
| langchain | 1.000 | 6/6 | 100.0% | True | 68781/897 | 4 | 10 | 16831.7 | 4 | 16209.4 | 4 | 622.3 | 5 | 0.019272 |
| deepagents | 1.000 | 6/6 | 100.0% | True | 87252/928 | 5 | 10 | 15388.0 | 1 | 15220.9 | 2 | 167.1 | 3 | 0.022832 |
| adk | 1.000 | 6/6 | 100.0% | True | 39194/970 | 1 | 0 | 15505.2 | 2 | 14964.9 | 1 | 540.3 | 4 | 0.000969 |

## Sample winners

- Official reward: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Action accuracy: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Agent token count: adk (40164.000)
- Agent wall latency: deepagents (15387.989)
- Agent model latency: adk (14964.913)
- Agent runtime overhead: ish_blackboard (26.446)

Provenance: τ²-bench commit `033bf082f48e4a3c6a1256208e93cf2ce9c3bb6f`, released preset `text-v1`, `en/retail`, configured model `<BENCHMARK_MODEL>`, official τ² simulator and scorer. The official half-duplex runner receives one action per adapter response; each adapter uses its framework-native tool loop and τ²'s same agent instruction.
Spend cap: $5.00. Estimated rates: $0.20/M input and $1.20/M output; not provider billing. This sample's estimated spend: $0.068401.
Parity limits: all frameworks use the same τ² tool schemas, Azure Responses API, medium reasoning effort, stateless `store=false`, no explicit temperature, 12 model calls per agent turn, 1,024 output tokens per call, zero retries, and a 180-second timeout. Function tools execute locally. DeepAgents native internal tools remain enabled and are not counted as τ² domain actions; they are part of the framework behavior under evaluation. There is no framework-specific total-token or cost cap; the $5 estimated-spend cap is shared by the campaign.
Run-specific τ² artifacts are written under framework/run_id directories; the campaign-level latest manifest is updated on each run.
The sample is too small for a statistically supported framework winner.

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

This is one selected task per framework; treat the table as a descriptive sample, not a leaderboard comparison. Read resource use alongside official reward, action accuracy, and database match. Agent wall time sums agent-turn durations, and residual subtracts summed model-call latency.
<!-- latest-mean-metrics:end -->
