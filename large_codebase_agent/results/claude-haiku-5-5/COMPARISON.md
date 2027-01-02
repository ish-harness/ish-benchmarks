# Large Codebase Coding Agent Benchmark

Model: `claude-haiku-5-5`. Repetitions per framework: 4; Total runs: 20.
Task: Multi-file repository (5 modules) with domain models, configuration constants, storage, and unit tests.
Experimental Parity: Identical prompt, identical tools, identical model, zero hardcoding, zero asymmetric hints.

| Framework | Correct | Mean Tokens (95% CI) | Mean Wall ms (95% CI) | Mean Model ms | Framework Overhead ms |
|---|---:|---:|---:|---:|---:|
| ish | 4/4 | 15617.2 (13828.0–18758.0) | 8224.6 (7413.9–9671.2) | 8150.1 | 74.5 |
| ish_blackboard | 4/4 | 18760.2 (18620.5–18972.5) | 8516.9 (8105.7–8928.1) | 8462.2 | 54.7 |
| langchain_react | 4/4 | 14560.0 (14000.5–15119.5) | 9134.1 (7858.8–10409.4) | 8511.8 | 622.3 |
| deepagents | 4/4 | 38727.0 (32710.2–46090.8) | 10246.8 (8853.1–11640.6) | 10083.4 | 163.4 |
| google_adk | 4/4 | 14630.2 (13962.2–15123.0) | 6699.4 (6512.0–6886.8) | 6364.0 | 335.4 |

## Performance Winners

- **Token Efficiency Winner**: **No clear winner** (lowest observed mean: langchain_react)
- **Wall Latency Winner**: **google_adk**
- **Harness Overhead Winner**: **No clear winner** (lowest observed mean: ish_blackboard)

