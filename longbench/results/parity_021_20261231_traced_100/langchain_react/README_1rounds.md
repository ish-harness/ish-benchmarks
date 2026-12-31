# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`
- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared 20-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.
- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.
- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.
- **Live Runs**: 100 across 1 round(s)
- **Failed runs**: 1; failed runs are scored incorrect and must be distinguished from completed answers.
- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.
- The selected first 100 items are canonical dataset rows (18 easy, 32 hard, 50 unknown; 14 long, 20 medium, 16 short, 50 unknown). Results describe this subset only.

## Summary Scorecard

| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`langchain_react`** | **56.0%** (56/100) | 100.0% | 12.6 | 51,197 | 11169.5 ms | 11084.3 ms | 85.2 ms | 6.1 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `langchain_react` (56.0%)
- **Mean tokens**: `langchain_react` (51,197)
- **Mean wall time**: `langchain_react` (11169.5 ms)
- **Mean model time**: `langchain_react` (11084.3 ms)
- **Mean agent + tool residual**: `langchain_react` (85.2 ms)
- **Tool use rate**: `langchain_react` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `langchain_react` | A | ✅ | 13 | 5 | 20,983 | 7813 | 7779 | 33 |
| 1 | `66ec3d1d` | Single-Document QA | `langchain_react` | B | ✅ | 12 | 4 | 12,015 | 7485 | 7458 | 27 |
| 1 | `6725dc28` | Long In-context Lear | `langchain_react` | D | ✅ | 22 | 10 | 200,242 | 19136 | 19079 | 57 |
| 1 | `66ecfe1e` | Single-Document QA | `langchain_react` | C | ❌ | 14 | 6 | 37,527 | 11374 | 11338 | 37 |
| 1 | `66fa7f1d` | Multi-Document QA | `langchain_react` | D | ✅ | 11 | 3 | 8,895 | 6216 | 6175 | 41 |
| 1 | `6723a1cc` | Single-Document QA | `langchain_react` | D | ✅ | 8 | 3 | 26,882 | 5234 | 5208 | 26 |
| 1 | `6724c788` | Long Structured Data | `langchain_react` | B | ✅ | 52 | 19 | 140,549 | 33354 | 33216 | 139 |
| 1 | `66ebee0a` | Multi-Document QA | `langchain_react` | D | ❌ | 10 | 4 | 14,036 | 8250 | 8220 | 30 |
| 1 | `670fbae0` | Single-Document QA | `langchain_react` | A | ✅ | 28 | 18 | 281,778 | 27184 | 27085 | 99 |
| 1 | `6725d977` | Long In-context Lear | `langchain_react` | A | ✅ | 22 | 15 | 115,891 | 29298 | 29216 | 81 |
| 1 | `671b3fa1` | Long-dialogue Histor | `langchain_react` | C | ✅ | 5 | 6 | 14,014 | 14033 | 14005 | 28 |
| 1 | `66f3e58c` | Multi-Document QA | `langchain_react` | B | ✅ | 22 | 5 | 32,402 | 14159 | 14115 | 44 |
| 1 | `6725e2fe` | Single-Document QA | `langchain_react` | D | ✅ | 8 | 3 | 23,592 | 4831 | 4805 | 26 |
| 1 | `66f2a414` | Long Structured Data | `langchain_react` | B | ❌ | 4 | 3 | 12,442 | 4069 | 4049 | 20 |
| 1 | `66ee4c55` | Single-Document QA | `langchain_react` | D | ✅ | 19 | 6 | 49,531 | 11509 | 11465 | 44 |
| 1 | `66f4cd2c` | Single-Document QA | `langchain_react` | D | ❌ | 16 | 6 | 20,541 | 10572 | 10522 | 50 |
| 1 | `66f2c44e` | Multi-Document QA | `langchain_react` | C | ✅ | 17 | 7 | 119,688 | 14683 | 14629 | 55 |
| 1 | `66ec3fa7` | Long In-context Lear | `langchain_react` | B | ✅ | 13 | 4 | 10,272 | 5722 | 5687 | 35 |
| 1 | `66fe8eb3` | Single-Document QA | `langchain_react` | D | ❌ | 7 | 6 | 20,872 | 8157 | 8126 | 30 |
| 1 | `6724631e` | Single-Document QA | `langchain_react` | D | ✅ | 21 | 7 | 155,751 | 16350 | 16296 | 53 |
| 1 | `66f2cacb` | Multi-Document QA | `langchain_react` | C | ✅ | 8 | 3 | 26,667 | 5466 | 5439 | 27 |
| 1 | `66ed3148` | Single-Document QA | `langchain_react` | B | ❌ | 10 | 7 | 42,000 | 9052 | 9012 | 41 |
| 1 | `66f016e6` | Multi-Document QA | `langchain_react` | D | ✅ | 17 | 5 | 29,621 | 9156 | 9115 | 42 |
| 1 | `67246903` | Single-Document QA | `langchain_react` | A | ✅ | 9 | 5 | 39,935 | 8994 | 8964 | 30 |
| 1 | `66f618f1` | Single-Document QA | `langchain_react` | D | ❌ | 9 | 4 | 10,475 | 6844 | 6818 | 26 |
