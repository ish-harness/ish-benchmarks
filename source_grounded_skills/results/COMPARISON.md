# Source-grounded skills results

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).

Model: `<BENCHMARK_MODEL>`; repetitions: 4

Correctness requires the expected fact, source attribution, quoted evidence, and telemetry confirming the supporting skill was read. Adjacent skill reads are recorded separately and do not invalidate an otherwise supported answer. Token winner requires a non-overlapping bootstrap 95% mean interval.

## progressive_skills

| Framework | Full passes | Mean checks | Mean tokens (95% CI) | Token rank | Mean wall ms (95% CI) | Wall rank | Mean model ms | Model rank | Framework/tool residual ms | Source grounded | Adjacent reads |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 3/4 | 37.5/38 | 11052.2 (10912.0–11228.2) | 5 | 7236.7 (6649.1–7777.2) | 3 | 7103.4 | 3 | 133.4 | 75.0% | 100.0% |
| google_adk | 4/4 | 38.0/38 | 7334.8 (7235.5–7432.8) | 4 | 7839.2 (6736.4–8944.7) | 4 | 7691.2 | 4 | 148.0 | 100.0% | 100.0% |
| ish | 4/4 | 38.0/38 | 4171.5 (4080.5–4256.5) | 1 | 5715.3 (5077.9–6324.0) | 1 | 5635.8 | 1 | 79.5 | 100.0% | 100.0% |
| ish_blackboard | 3/4 | 37.8/38 | 4984.5 (4911.5–5057.5) | 2 | 5733.8 (5242.0–6196.6) | 2 | 5716.0 | 2 | 17.8 | 75.0% | 100.0% |
| langchain_react | 4/4 | 38.0/38 | 5812.2 (5717.5–5911.5) | 3 | 8376.2 (7605.4–9339.7) | 5 | 8219.4 | 5 | 156.8 | 100.0% | 100.0% |

Token winner: **ish**.
