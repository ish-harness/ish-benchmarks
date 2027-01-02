# Live coding benchmark

Model: `claude-haiku-5-5`. Repetitions per framework: 4; total runs: 20.
Correctness requires the agent to run the provided tests, preserve the immutable test file, and pass an independent post-run execution of those tests.
Winner rule: all repetitions must be correct and a metric's bootstrap 95% mean interval must be strictly below every other correctness-eligible framework's interval. Four repetitions provide an initial comparison, not a broad coding benchmark.
Model latency is summed at each framework adapter boundary. Framework/tool residual is total wall time minus model-call time; it includes tools and scheduling, not only framework CPU work.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework/tool residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ish | 4/4 | 3725 (3676–3795) | 1 | 3023.4 (2832.6–3214.3) | 1 | 2997.4 (2814.3–3180.6) | 1 | 26.1 |
| langchain_react | 4/4 | 3974 (3639–4574) | 2 | 3771.6 (3162.8–4700.6) | 3 | 3170.4 (2953.3–3423.5) | 3 | 601.2 |
| google_adk | 4/4 | 3980 (3940–4040) | 3 | 4233.8 (3915.3–4552.2) | 5 | 3963.3 (3736.8–4245.3) | 5 | 270.4 |
| ish_blackboard | 4/4 | 7152 (7116–7187) | 4 | 3066.9 (2873.1–3175.7) | 2 | 3047.0 (2854.3–3154.9) | 2 | 19.9 |
| deepagents | 4/4 | 14721 (14657–14775) | 5 | 3904.9 (3619.4–4097.4) | 4 | 3825.7 (3540.2–4013.1) | 4 | 79.2 |

## Winners

- Token efficiency: **No clear winner** (lowest observed mean: ish).
- End-to-end wall latency: **No clear winner** (lowest observed mean: ish).
- Model-call latency: **No clear winner** (lowest observed mean: ish).
