# Independent tool fanout results

Model: `<BENCHMARK_MODEL>`; repetitions: 4

Correctness gates eligibility. Token, wall-latency, and model-latency winners require a non-overlapping bootstrap 95% mean interval. Framework/tool residual is not CPU-only time.

## independent_signal_fanout

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Tool span ms | Peak concurrency | Overlap runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 4/4 | 4506.5 (4502.0–4511.0) | 5 | 3382.1 (2804.1–4437.5) | 5 | 2807.6 | 4 | 574.5 | 158.7 | 3.0 | 100.0% |
| google_adk | 4/4 | 687.5 (683.0–692.0) | 3 | 3217.7 (2506.6–4277.7) | 4 | 2716.8 | 2 | 500.9 | 474.2 | 1.0 | 0.0% |
| ish | 4/4 | 620.8 (619.5–622.0) | 1 | 3080.5 (2449.5–4219.0) | 3 | 2913.0 | 5 | 167.5 | 159.7 | 3.0 | 100.0% |
| ish_blackboard | 4/4 | 1553.5 (1548.5–1558.8) | 4 | 2671.8 (2559.8–2814.8) | 1 | 2498.1 | 1 | 173.7 | 156.9 | 3.0 | 100.0% |
| langchain_react | 4/4 | 623.8 (620.0–627.5) | 2 | 2914.2 (2489.2–3291.4) | 2 | 2737.9 | 3 | 176.4 | 157.5 | 3.0 | 100.0% |

Token-efficiency winner: **No clear winner**; lowest observed mean: **ish**.
End-to-end latency winner: **No clear winner**; lowest observed mean: **ish_blackboard**.
Model-call latency winner: **No clear winner**; lowest observed mean: **ish_blackboard**.
