# Independent tool fanout results

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).

Model: `<BENCHMARK_MODEL>`; repetitions: 4

Correctness gates eligibility. Token, wall-latency, and model-latency winners require a non-overlapping bootstrap 95% mean interval. Framework/tool residual is not CPU-only time.

## independent_signal_fanout

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Tool span ms | Peak concurrency | Overlap runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 4/4 | 4510.2 (4508.5–4512.2) | 5 | 2945.5 (2575.1–3467.6) | 2 | 2615.8 | 1 | 329.7 | 158.7 | 3.0 | 100.0% |
| google_adk | 4/4 | 692.5 (689.5–694.0) | 3 | 3039.3 (2780.8–3235.0) | 3 | 2898.4 | 4 | 140.9 | 471.5 | 1.0 | 0.0% |
| ish | 4/4 | 628.0 (626.5–629.5) | 2 | 3265.3 (2561.9–4389.8) | 5 | 3102.1 | 5 | 163.2 | 158.6 | 3.0 | 100.0% |
| ish_blackboard | 4/4 | 1480.0 (1472.5–1487.5) | 4 | 3243.3 (2995.2–3533.1) | 4 | 2703.3 | 3 | 540.0 | 475.2 | 1.0 | 0.0% |
| langchain_react | 4/4 | 623.2 (620.5–625.0) | 1 | 2874.1 (2477.7–3360.2) | 1 | 2695.2 | 2 | 178.8 | 159.0 | 3.0 | 100.0% |

Token-efficiency winner: **langchain_react**; lowest observed mean: **langchain_react**.
End-to-end latency winner: **No clear winner**; lowest observed mean: **langchain_react**.
Model-call latency winner: **No clear winner**; lowest observed mean: **deepagents**.
