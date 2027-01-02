# Native workflow comparison

Model: `claude-haiku-5-5`; repetitions: 4 per framework.
Correctness gates eligibility. Ranks are descriptive mean ordering; a winner requires all repetitions to pass and a strictly separated bootstrap 95% mean interval.
Wall time includes model latency and orchestration. Framework overhead is the wall-minus-model residual, not CPU-only time.

| Framework | Correct | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms (95% CI) | Model rank | Framework residual ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google_adk | 4/4 | 3851.5 (3822.0–3906.0) | 3 | 4510.2 (4273.8–4693.7) | 3 | 4486.4 (4267.6–4667.5) | 3 | 23.8 |
| ish | 4/4 | 3783.2 (3728.8–3844.2) | 2 | 4296.1 (4164.3–4462.9) | 1 | 4264.9 (4149.5–4391.1) | 1 | 31.2 |
| ish_blackboard | 4/4 | 10723.0 (10705.0–10744.2) | 4 | 4732.6 (4542.3–4904.4) | 4 | 4722.8 (4531.4–4894.6) | 4 | 9.8 |
| langgraph | 4/4 | 2672.0 (2616.0–2704.0) | 1 | 4331.9 (4056.5–4569.4) | 2 | 4320.0 (4038.7–4561.7) | 2 | 11.8 |

## Winners

- Token efficiency: **langgraph** (lowest observed mean: langgraph).
- End-to-end wall latency: **No clear winner** (lowest observed mean: ish).
- Model-call latency: **No clear winner** (lowest observed mean: ish).
