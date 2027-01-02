# Source-grounded skills results

Model: `claude-haiku-5-5`; repetitions: 4

Correctness requires the expected fact, source attribution, quoted evidence, and telemetry confirming the supporting skill was read. Adjacent skill reads are recorded separately and do not invalidate an otherwise supported answer. Token winner requires a non-overlapping bootstrap 95% mean interval.

## progressive_skills

| Framework | Full passes | Mean checks | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Source grounded | Adjacent reads |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 0/4 | 9.0/38 | 20577.5 (20368.0–20704.5) | 4 | 6441.7 (6169.7–6713.7) | 1 | 6347.8 | 1 | 93.9 | 0.0% | 100.0% |
| google_adk | 0/4 | 9.0/38 | 12398.0 (12254.5–12541.5) | 2 | 7062.0 (6843.8–7376.3) | 3 | 6819.7 | 3 | 242.4 | 0.0% | 100.0% |
| ish | 0/4 | 9.0/38 | 18289.5 (14952.0–21627.0) | 3 | 11363.8 (9825.3–12902.4) | 5 | 11328.7 | 5 | 35.2 | 0.0% | 100.0% |
| ish_blackboard | 0/4 | 9.0/38 | 21723.2 (17723.0–25723.5) | 5 | 11278.6 (9300.4–13256.7) | 4 | 11268.2 | 4 | 10.4 | 0.0% | 100.0% |
| langchain_react | 0/4 | 9.0/38 | 11066.5 (10938.2–11197.2) | 1 | 7061.5 (6688.4–7704.1) | 2 | 6703.4 | 2 | 358.1 | 0.0% | 100.0% |

Token winner: **No clear winner**.
