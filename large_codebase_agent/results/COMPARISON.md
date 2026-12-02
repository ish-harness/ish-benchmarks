# Large Codebase Coding Agent Benchmark

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).

Model: `<BENCHMARK_MODEL>`. Repetitions per framework: 4; Total runs: 20.
Task: Multi-file repository (5 modules) with domain models, configuration constants, storage, and unit tests.
Experimental Parity: Identical prompt, identical tools, identical model, zero hardcoding, zero asymmetric hints.

| Framework | Correct | Mean Tokens (95% CI) | Mean Wall ms (95% CI) | Mean Model ms | Framework Overhead ms |
|---|---:|---:|---:|---:|---:|
| ish | 4/4 | 9235.0 (8444.5–10256.8) | 8034.6 (6495.0–10139.0) | 7936.2 | 98.4 |
| ish_blackboard | 4/4 | 13085.8 (11454.8–14532.0) | 7991.1 (7365.0–8617.1) | 7883.0 | 108.1 |
| langchain_react | 4/4 | 10338.2 (9690.8–10801.5) | 8151.9 (7558.5–8626.2) | 7890.8 | 261.2 |
| deepagents | 4/4 | 25466.2 (23274.0–27658.5) | 9943.2 (9085.4–10725.1) | 9761.9 | 181.3 |
| google_adk | 4/4 | 10107.2 (8984.0–10810.2) | 8028.6 (7384.7–8804.0) | 7932.8 | 95.7 |

## Performance Winners

- **Token Efficiency Winner**: **ish**
- **Wall Latency Winner**: **ish_blackboard**
- **Harness Overhead Winner**: **google_adk**

