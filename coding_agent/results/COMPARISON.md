# Live coding benchmark

Model: `<BENCHMARK_MODEL>`. Repetitions per framework: 4; total runs: 20.
Correctness requires the agent to run the provided tests, preserve the immutable test file, and pass an independent post-run execution of those tests.
Winner rule: all repetitions must be correct and a metric's bootstrap 95% mean interval must be strictly below every other correctness-eligible framework's interval. Four repetitions provide an initial comparison, not a broad coding benchmark.
Model latency is summed at each framework adapter boundary. Framework/tool residual is total wall time minus model-call time; it includes tools and scheduling, not only framework CPU work.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework/tool residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google_adk | 4/4 | 1531 (1526–1536) | 1 | 7903.4 (4887.6–13338.9) | 3 | 7763.6 (4866.0–12961.6) | 3 | 139.7 |
| ish | 4/4 | 1812 (1422–2203) | 2 | 6901.4 (4796.0–9760.5) | 2 | 6793.9 (4608.9–9656.7) | 2 | 107.5 |
| langchain_react | 4/4 | 2134 (1760–2332) | 3 | 8447.4 (5956.2–11021.4) | 4 | 8104.4 (5906.2–10955.9) | 4 | 343.0 |
| ish_blackboard | 4/4 | 4284 (3518–5172) | 4 | 8913.0 (7978.2–9883.1) | 5 | 8877.2 (7942.5–9846.0) | 5 | 35.7 |
| deepagents | 4/4 | 9292 (9276–9308) | 5 | 6247.2 (5098.4–8041.5) | 1 | 6140.9 (4967.8–7938.7) | 1 | 106.4 |

## Winners

- Token efficiency: **No clear winner** (lowest observed mean: google_adk).
- End-to-end wall latency: **No clear winner** (lowest observed mean: deepagents).
- Model-call latency: **No clear winner** (lowest observed mean: deepagents).
