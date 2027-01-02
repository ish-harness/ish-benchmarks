# Independent tool fanout results

Model: `claude-haiku-5-5`; repetitions: 4

Correctness gates eligibility. Token, wall-latency, and model-latency winners require a non-overlapping bootstrap 95% mean interval. Framework/tool residual is not CPU-only time.

## independent_signal_fanout

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Tool span ms | Peak concurrency | Overlap runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 4/4 | 9245.0 (9233.8–9258.8) | 5 | 3228.9 (2780.7–4004.3) | 5 | 2690.3 | 5 | 538.5 | 158.0 | 3.0 | 100.0% |
| google_adk | 4/4 | 2042.2 (2028.2–2065.5) | 3 | 2926.6 (2513.0–3467.6) | 4 | 2649.1 | 4 | 277.5 | 474.3 | 1.0 | 0.0% |
| ish | 4/4 | 1914.2 (1909.5–1920.2) | 1 | 2316.6 (2219.1–2400.9) | 2 | 2157.9 | 2 | 158.6 | 155.4 | 3.0 | 100.0% |
| ish_blackboard | 4/4 | 4072.2 (4067.0–4078.0) | 4 | 2195.9 (2135.1–2236.2) | 1 | 2030.6 | 1 | 165.2 | 158.6 | 3.0 | 100.0% |
| langchain_react | 4/4 | 1924.2 (1917.5–1929.0) | 2 | 2500.8 (2435.7–2556.2) | 3 | 2335.3 | 3 | 165.5 | 154.1 | 3.0 | 100.0% |

Token-efficiency winner: **No clear winner**; lowest observed mean: **ish**.
End-to-end latency winner: **No clear winner**; lowest observed mean: **ish_blackboard**.
Model-call latency winner: **No clear winner**; lowest observed mean: **ish_blackboard**.
