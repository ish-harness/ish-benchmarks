# Native workflow comparison

Model: `<BENCHMARK_MODEL>`; repetitions: 4 per framework.
Correctness gates eligibility. Ranks are descriptive mean ordering; a winner requires all repetitions to pass and a strictly separated bootstrap 95% mean interval.
Wall time includes model latency and orchestration. Framework overhead is the wall-minus-model residual, not CPU-only time.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google_adk | 4/4 | 1145.2 (1135.2–1155.0) | 2 | 6473.4 (6056.2–6950.9) | 2 | 6390.4 (5987.2–6840.7) | 2 | 83.0 |
| ish | 4/4 | 1128.8 (1123.8–1133.5) | 1 | 6151.1 (5613.3–6688.9) | 1 | 6125.5 (5594.8–6656.2) | 1 | 25.6 |
| ish_blackboard | 4/4 | 4132.8 (4121.5–4145.8) | 4 | 6968.2 (6210.0–8199.0) | 3 | 6944.3 (6186.5–8174.6) | 3 | 23.9 |
| langgraph | 4/4 | 1383.2 (1374.0–1392.5) | 3 | 7585.2 (6541.2–8768.9) | 4 | 7567.5 (6524.3–8751.8) | 4 | 17.6 |

## Winners

- Token efficiency: **ish** (lowest observed mean: ish).
- End-to-end wall latency: **No clear winner** (lowest observed mean: ish).
- Model-call latency: **No clear winner** (lowest observed mean: ish).
