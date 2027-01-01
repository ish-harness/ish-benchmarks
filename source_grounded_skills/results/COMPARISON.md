# Source-grounded skills results

Model: `<BENCHMARK_MODEL>`; repetitions: 4

Correctness requires the expected fact, source attribution, quoted evidence, and telemetry confirming the supporting skill was read. Adjacent skill reads are recorded separately and do not invalidate an otherwise supported answer. Token winner requires a non-overlapping bootstrap 95% mean interval.

## progressive_skills

| Framework | Full passes | Mean checks | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Source grounded | Adjacent reads |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 4/4 | 38.0/38 | 11007.5 (10922.5–11126.2) | 5 | 6675.8 (6313.7–6980.6) | 3 | 6511.0 | 3 | 164.7 | 100.0% | 100.0% |
| google_adk | 4/4 | 38.0/38 | 7362.0 (7279.0–7455.0) | 4 | 7612.1 (6880.5–8343.8) | 4 | 7080.9 | 4 | 531.2 | 100.0% | 100.0% |
| ish | 4/4 | 38.0/38 | 4128.8 (4070.0–4187.5) | 1 | 5446.8 (5054.8–5836.5) | 1 | 5423.6 | 1 | 23.2 | 100.0% | 100.0% |
| ish_blackboard | 4/4 | 38.0/38 | 4977.0 (4929.2–5020.0) | 2 | 5460.5 (5354.7–5566.4) | 2 | 5443.2 | 2 | 17.3 | 100.0% | 100.0% |
| langchain_react | 4/4 | 38.0/38 | 5762.8 (5741.5–5789.2) | 3 | 7715.4 (7185.9–8549.0) | 5 | 7381.5 | 5 | 333.9 | 100.0% | 100.0% |

Token winner: **ish**.
