# Large Codebase Coding Agent Benchmark

Model: `<BENCHMARK_MODEL>`. Repetitions per framework: 4; Total runs: 20.
Task: Multi-file repository (5 modules) with domain models, configuration constants, storage, and unit tests.
Experimental Parity: Identical prompt, identical tools, identical model, zero hardcoding, zero asymmetric hints.

| Framework | Correct | Mean Tokens (95% CI) | Mean Wall ms (95% CI) | Mean Model ms | Framework Overhead ms |
|---|---:|---:|---:|---:|---:|
| ish | 4/4 | 10179.5 (9634.0–10725.0) | 6595.7 (6085.1–7317.4) | 6484.4 | 111.4 |
| ish_blackboard | 4/4 | 14568.0 (13832.8–14949.0) | 9020.5 (7460.4–10580.5) | 8908.8 | 111.6 |
| langchain_react | 4/4 | 11905.8 (11063.5–12560.0) | 8703.8 (7715.6–9791.3) | 7805.4 | 898.5 |
| deepagents | 4/4 | 26184.8 (23497.5–28240.8) | 10821.9 (10038.6–11557.6) | 10601.3 | 220.6 |
| google_adk | 4/4 | 10971.0 (10509.5–11822.2) | 7735.4 (6500.7–9866.0) | 7142.4 | 593.0 |

## Performance Winners

- **Token Efficiency Winner**: **No clear winner** (lowest observed mean: ish)
- **Wall Latency Winner**: **No clear winner** (lowest observed mean: ish)
- **Harness Overhead Winner**: **No clear winner** (lowest observed mean: ish)

