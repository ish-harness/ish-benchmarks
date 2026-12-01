# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by the configured reasoning model); **reasoning effort**: `medium`
- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared 20-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.
- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.
- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.
- **Live Runs**: 100 across 1 round(s)
- **Failed runs**: 0; failed runs are scored incorrect and must be distinguished from completed answers.
- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.
- The selected first 100 items are canonical dataset rows (18 easy, 32 hard, 50 unknown; 14 long, 20 medium, 16 short, 50 unknown). Results describe this subset only.

## Summary Scorecard

| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`ish`** | **58.0%** (58/100) | 100.0% | 11.6 | 37,777 | 11142.9 ms | 11070.9 ms | 72.0 ms | 5.1 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish` (58.0%)
- **Mean tokens**: `ish` (37,777)
- **Mean wall time**: `ish` (11142.9 ms)
- **Mean model time**: `ish` (11070.9 ms)
- **Mean agent + tool residual**: `ish` (72.0 ms)
- **Tool use rate**: `ish` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish` | A | ✅ | 11 | 4 | 15,274 | 6547 | 6517 | 31 |
| 1 | `66ec3d1d` | Single-Document QA | `ish` | B | ✅ | 12 | 4 | 13,681 | 8477 | 8435 | 42 |
| 1 | `6725dc28` | Long In-context Lear | `ish` | D | ❌ | 18 | 10 | 156,643 | 23704 | 23633 | 71 |
| 1 | `66ecfe1e` | Single-Document QA | `ish` | C | ❌ | 7 | 3 | 8,061 | 6117 | 6080 | 37 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish` | D | ✅ | 12 | 3 | 9,048 | 5871 | 5836 | 36 |
| 1 | `6723a1cc` | Single-Document QA | `ish` | D | ✅ | 8 | 3 | 26,722 | 7162 | 7107 | 55 |
| 1 | `6724c788` | Long Structured Data | `ish` | B | ❌ | 33 | 20 | 103,417 | 49244 | 49111 | 133 |
| 1 | `66ebee0a` | Multi-Document QA | `ish` | D | ❌ | 10 | 4 | 15,005 | 10403 | 10356 | 46 |
| 1 | `670fbae0` | Single-Document QA | `ish` | A | ❌ | 53 | 14 | 272,479 | 30840 | 30718 | 122 |
| 1 | `6725d977` | Long In-context Lear | `ish` | A | ✅ | 15 | 7 | 22,387 | 24452 | 24388 | 63 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish` | C | ✅ | 10 | 8 | 21,601 | 18413 | 18365 | 48 |
| 1 | `66f3e58c` | Multi-Document QA | `ish` | B | ✅ | 19 | 5 | 30,412 | 14012 | 13919 | 93 |
| 1 | `6725e2fe` | Single-Document QA | `ish` | D | ✅ | 7 | 3 | 20,156 | 4997 | 4963 | 34 |
| 1 | `66f2a414` | Long Structured Data | `ish` | B | ❌ | 5 | 3 | 8,344 | 4014 | 3938 | 76 |
| 1 | `66ee4c55` | Single-Document QA | `ish` | D | ✅ | 14 | 5 | 29,598 | 9834 | 9722 | 112 |
| 1 | `66f4cd2c` | Single-Document QA | `ish` | D | ✅ | 11 | 4 | 10,091 | 8077 | 8008 | 69 |
| 1 | `66f2c44e` | Multi-Document QA | `ish` | C | ✅ | 14 | 6 | 75,738 | 12065 | 11991 | 74 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish` | B | ✅ | 11 | 5 | 13,296 | 7938 | 7848 | 89 |
| 1 | `66fe8eb3` | Single-Document QA | `ish` | D | ❌ | 6 | 5 | 18,177 | 8308 | 8257 | 51 |
| 1 | `6724631e` | Single-Document QA | `ish` | D | ✅ | 17 | 6 | 103,501 | 15623 | 15518 | 105 |
| 1 | `66f2cacb` | Multi-Document QA | `ish` | C | ✅ | 8 | 3 | 25,110 | 6080 | 6004 | 76 |
| 1 | `66ed3148` | Single-Document QA | `ish` | B | ❌ | 7 | 6 | 26,097 | 11533 | 11478 | 55 |
| 1 | `66f016e6` | Multi-Document QA | `ish` | D | ✅ | 14 | 4 | 14,159 | 8168 | 8104 | 64 |
| 1 | `67246903` | Single-Document QA | `ish` | A | ✅ | 8 | 3 | 27,025 | 6324 | 6260 | 64 |
| 1 | `66f618f1` | Single-Document QA | `ish` | D | ❌ | 11 | 4 | 11,422 | 8347 | 8307 | 40 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
