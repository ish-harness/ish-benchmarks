# Native workflow comparison

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).

Model: `<BENCHMARK_MODEL>`; repetitions: 4 per framework.
Correctness gates eligibility. Ranks are descriptive mean ordering; a winner requires all repetitions to pass and a strictly separated bootstrap 95% mean interval.
Wall time includes model latency and orchestration. Framework overhead is the wall-minus-model residual, not CPU-only time.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google_adk | 4/4 | 1144.0 (1133.5–1157.2) | 2 | 6357.9 (5885.8–6920.7) | 1 | 6331.4 (5865.3–6881.0) | 1 | 26.4 |
| ish | 4/4 | 1109.5 (1103.5–1119.8) | 1 | 7443.7 (6925.8–8106.9) | 3 | 7435.7 (6919.5–8098.8) | 3 | 8.0 |
| ish_blackboard | 4/4 | 3899.0 (3886.0–3915.8) | 4 | 8083.2 (6769.4–9247.7) | 4 | 8074.2 (6760.4–9239.0) | 4 | 9.0 |
| langgraph | 4/4 | 1367.5 (1344.0–1391.0) | 3 | 7268.5 (6225.1–8375.9) | 2 | 7250.0 (6206.4–8356.2) | 2 | 18.4 |

## Winners

- Token efficiency: **ish** (lowest observed mean: ish).
- End-to-end wall latency: **No clear winner** (lowest observed mean: google_adk).
- Model-call latency: **No clear winner** (lowest observed mean: google_adk).
