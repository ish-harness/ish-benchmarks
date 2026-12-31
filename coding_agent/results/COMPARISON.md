# Live coding benchmark

Model: `<BENCHMARK_MODEL>`. Repetitions per framework: 4; total runs: 20.
Correctness requires the agent to run the provided tests, preserve the immutable test file, and pass an independent post-run execution of those tests.
Winner rule: all repetitions must be correct and a metric's bootstrap 95% mean interval must be strictly below every other correctness-eligible framework's interval. Four repetitions provide an initial comparison, not a broad coding benchmark.
Model latency is summed at each framework adapter boundary. Framework/tool residual is total wall time minus model-call time; it includes tools and scheduling, not only framework CPU work.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework/tool residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google_adk | 4/4 | 1917 (1530–2304) | 1 | 7743.1 (6471.9–9277.0) | 4 | 7169.9 (6440.0–7899.8) | 4 | 573.2 |
| ish | 4/4 | 1958 (1540–2376) | 2 | 5602.2 (4993.6–6210.8) | 2 | 5554.6 (4942.0–6167.1) | 2 | 47.6 |
| langchain_react | 4/4 | 2168 (1746–2408) | 3 | 8061.4 (6314.6–10373.7) | 5 | 7230.4 (6260.2–7994.2) | 5 | 831.0 |
| ish_blackboard | 4/4 | 4136 (3516–4757) | 4 | 5117.1 (4645.0–5641.0) | 1 | 5074.8 (4603.3–5597.9) | 1 | 42.3 |
| deepagents | 4/4 | 10034 (9316–11436) | 5 | 6383.9 (5840.8–6800.9) | 3 | 6242.8 (5750.0–6707.5) | 3 | 141.1 |

## Winners

- Token efficiency: **No clear winner** (lowest observed mean: google_adk).
- End-to-end wall latency: **No clear winner** (lowest observed mean: ish_blackboard).
- Model-call latency: **No clear winner** (lowest observed mean: ish_blackboard).
