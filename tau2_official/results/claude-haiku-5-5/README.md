# Official τ²-bench sample results

Official evaluator on one frozen English retail `text-v1` task (task 6). This is a task sample using the configured model, not a τ² leaderboard score.

| Framework | Official reward | Actions | Action accuracy | DB match | Agent tokens (in/out) | Token rank | Model requests | Agent wall ms | Wall rank | Agent model ms | Model rank | Agent runtime ms | Runtime rank | Estimated spend USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ish | 1.000 | 6/6 | 100.0% | True | 103690/2535 | 4 | 11 | 13051.9 | 1 | 12995.5 | 2 | 56.4 | 1 | 0.027220 |
| ish_blackboard | 1.000 | 6/6 | 100.0% | True | 102309/2255 | 3 | 10 | 13427.2 | 2 | 13368.9 | 3 | 58.3 | 2 | 0.026227 |
| langchain | 1.000 | 6/6 | 100.0% | True | 95405/2528 | 2 | 10 | 15004.8 | 3 | 12978.6 | 1 | 2026.2 | 5 | 0.027436 |
| deepagents | 1.000 | 6/6 | 100.0% | True | 138477/3094 | 5 | 10 | 19768.9 | 4 | 19519.7 | 4 | 249.2 | 3 | 0.037177 |
| adk | 1.000 | 6/6 | 100.0% | True | 91703/1946 | 1 | 11 | 20670.6 | 5 | 19750.9 | 5 | 919.7 | 4 | 0.024600 |

## Best observed values (one task; not winners)

- Official reward: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Action accuracy: ish, ish_blackboard, langchain, deepagents, adk (1.000)
- Agent token count: adk (93649.000)
- Agent wall latency: ish (13051.919)
- Agent model latency: langchain (12978.570)
- Agent runtime overhead: ish (56.411)

Provenance: τ²-bench commit `033bf082f48e4a3c6a1256208e93cf2ce9c3bb6f`, released preset `text-v1`, `en/retail`, configured model `claude-haiku-5-5`, official τ² simulator and scorer. The official half-duplex runner receives one action per adapter response; each adapter uses its framework-native tool loop and τ²'s same agent instruction.
Spend cap: $5.00. Estimated rates: $0.20/M input and $1.20/M output; not provider billing. This sample's estimated spend: $0.142660.
Parity limits: all frameworks use the same τ² tool schemas; every framework agent uses the Anthropic Messages API (the τ² user and judges use Chat Completions), with medium reasoning effort, stateless `store=false`, no explicit temperature, 12 model calls per agent turn, 1,024 output tokens per call, zero retries, and a 180-second timeout. Function tools execute locally. DeepAgents native internal tools remain enabled and are not counted as τ² domain actions; they are part of the framework behavior under evaluation. There is no framework-specific total-token or cost cap; the $5 estimated-spend cap is shared by the campaign.
Run-specific τ² artifacts are written under framework/run_id directories; the campaign-level latest manifest is updated on each run.
The sample is too small for a statistically supported framework winner.
