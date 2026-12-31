# Official τ²-bench sample results

Official evaluator on one frozen English retail `text-v1` task (task 6). This is a task sample using the configured model, not a τ² leaderboard score.

| Framework | Official reward | Actions | Action accuracy | DB match | Agent tokens (in/out) | Token rank | Model requests | Agent wall ms | Wall rank | Agent model ms | Model rank | Agent runtime ms | Runtime rank | Estimated spend USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ish | 1.000 | 6/6 | 100.0% | True | 50299/1078 | 2 | 10 | 14425.7 | 2 | 14210.1 | 2 | 215.6 | 2 | 0.012601 |
| ish_blackboard | 1.000 | 6/6 | 100.0% | True | 54886/864 | 3 | 10 | 13790.0 | 1 | 13723.8 | 1 | 66.2 | 1 | 0.013188 |
| langchain | 1.000 | 6/6 | 100.0% | True | 57336/851 | 4 | 9 | 16436.2 | 3 | 15150.7 | 3 | 1285.5 | 5 | 0.015560 |
| deepagents | 1.000 | 6/6 | 100.0% | True | 93626/1107 | 5 | 10 | 18954.4 | 5 | 18609.1 | 5 | 345.3 | 3 | 0.025578 |
| adk | 1.000 | 6/6 | 100.0% | True | 39100/920 | 1 | 0 | 16869.6 | 4 | 15602.1 | 4 | 1267.5 | 4 | 0.000934 |

Spend caveat: the saved estimated spend for `adk` (and the sample total) excludes the agent's own tokens; its model requests were not metered in this recorded run, so it shows 0 requests. It covers the τ² user and judge calls only. The agent token columns are complete.

## Best observed values (one task; not winners)

- Official reward: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Action accuracy: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Agent token count: adk (40020.000)
- Agent wall latency: ish_blackboard (13790.045)
- Agent model latency: ish_blackboard (13723.831)
- Agent runtime overhead: ish_blackboard (66.214)

Provenance: τ²-bench commit `033bf082f48e4a3c6a1256208e93cf2ce9c3bb6f`, released preset `text-v1`, `en/retail`, configured model `<BENCHMARK_MODEL>`, official τ² simulator and scorer. The official half-duplex runner receives one action per adapter response; each adapter uses its framework-native tool loop and τ²'s same agent instruction.
Spend cap: $5.00. Estimated rates: $0.20/M input and $1.20/M output; not provider billing. This sample's estimated spend: $0.067862.
Parity limits: all frameworks use the same τ² tool schemas; every framework agent uses the Azure Responses API (the τ² user and judges use Chat Completions), with medium reasoning effort, stateless `store=false`, no explicit temperature, 12 model calls per agent turn, 1,024 output tokens per call, zero retries, and a 180-second timeout. Function tools execute locally. DeepAgents native internal tools remain enabled and are not counted as τ² domain actions; they are part of the framework behavior under evaluation. There is no framework-specific total-token or cost cap; the $5 estimated-spend cap is shared by the campaign.
Run-specific τ² artifacts are written under framework/run_id directories; the campaign-level latest manifest is updated on each run.
The sample is too small for a statistically supported framework winner.
