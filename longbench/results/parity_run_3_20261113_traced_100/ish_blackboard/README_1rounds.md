# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by the configured reasoning model); **reasoning effort**: `medium`
- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared 20-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.
- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.
- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.
- **Live Runs**: 100 across 1 round(s)
- **Failed runs**: 2; failed runs are scored incorrect and must be distinguished from completed answers.
- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.
- The selected first 100 items are canonical dataset rows (18 easy, 32 hard, 50 unknown; 14 long, 20 medium, 16 short, 50 unknown). Results describe this subset only.

## Summary Scorecard

| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`ish_blackboard`** | **54.0%** (54/100) | 99.0% | 9.5 | 33,513 | 13770.0 ms | 12323.4 ms | 1446.7 ms | 4.5 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish_blackboard` (54.0%)
- **Mean tokens**: `ish_blackboard` (33,513)
- **Mean wall time**: `ish_blackboard` (13770.0 ms)
- **Mean model time**: `ish_blackboard` (12323.4 ms)
- **Mean agent + tool residual**: `ish_blackboard` (1446.7 ms)
- **Tool use rate**: `ish_blackboard` (99.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 3 | 9,252 | 6205 | 6162 | 43 |
| 1 | `66ec3d1d` | Single-Document QA | `ish_blackboard` | B | ✅ | 8 | 3 | 8,701 | 5431 | 5394 | 37 |
| 1 | `6725dc28` | Long In-context Lear | `ish_blackboard` | D | ❌ | 13 | 10 | 136,215 | 24495 | 24412 | 83 |
| 1 | `66ecfe1e` | Single-Document QA | `ish_blackboard` | C | ❌ | 9 | 4 | 16,049 | 7869 | 7786 | 83 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish_blackboard` | D | ✅ | 6 | 3 | 10,811 | 6664 | 6619 | 45 |
| 1 | `6723a1cc` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 12,136 | 6192 | 6115 | 77 |
| 1 | `6724c788` | Long Structured Data | `ish_blackboard` | B | ✅ | 17 | 9 | 33,140 | 14467 | 14354 | 114 |
| 1 | `66ebee0a` | Multi-Document QA | `ish_blackboard` | D | ❌ | 10 | 5 | 22,888 | 16251 | 16203 | 48 |
| 1 | `670fbae0` | Single-Document QA | `ish_blackboard` | A | ❌ | 24 | 8 | 65,228 | 17159 | 17023 | 136 |
| 1 | `6725d977` | Long In-context Lear | `ish_blackboard` | A | ✅ | 38 | 13 | 90,356 | 35780 | 35639 | 141 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish_blackboard` | C | ✅ | 6 | 4 | 13,658 | 7911 | 7856 | 55 |
| 1 | `66f3e58c` | Multi-Document QA | `ish_blackboard` | B | ✅ | 10 | 4 | 15,164 | 10625 | 10527 | 98 |
| 1 | `6725e2fe` | Single-Document QA | `ish_blackboard` | D | ✅ | 8 | 3 | 26,282 | 5714 | 5655 | 60 |
| 1 | `66f2a414` | Long Structured Data | `ish_blackboard` | B | ❌ | 2 | 2 | 6,921 | 3587 | 3491 | 96 |
| 1 | `66ee4c55` | Single-Document QA | `ish_blackboard` | D | ✅ | 16 | 6 | 58,789 | 17853 | 17712 | 141 |
| 1 | `66f4cd2c` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 4 | 13,349 | 8074 | 8000 | 73 |
| 1 | `66f2c44e` | Multi-Document QA | `ish_blackboard` | C | ✅ | 9 | 5 | 66,049 | 11947 | 11860 | 87 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish_blackboard` | B | ✅ | 8 | 3 | 15,634 | 6527 | 6436 | 91 |
| 1 | `66fe8eb3` | Single-Document QA | `ish_blackboard` | D | ❌ | 7 | 4 | 9,236 | 6432 | 6408 | 24 |
| 1 | `6724631e` | Single-Document QA | `ish_blackboard` | D | ✅ | 8 | 3 | 27,601 | 7022 | 6847 | 175 |
| 1 | `66f2cacb` | Multi-Document QA | `ish_blackboard` | C | ✅ | 12 | 4 | 55,979 | 8423 | 8301 | 123 |
| 1 | `66ed3148` | Single-Document QA | `ish_blackboard` | B | ❌ | 8 | 5 | 23,159 | 9691 | 9626 | 65 |
| 1 | `66f016e6` | Multi-Document QA | `ish_blackboard` | D | ✅ | 9 | 3 | 8,901 | 6294 | 6185 | 109 |
| 1 | `67246903` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 3 | 29,213 | 7688 | 7571 | 118 |
| 1 | `66f618f1` | Single-Document QA | `ish_blackboard` | D | ❌ | 8 | 3 | 8,053 | 5790 | 5752 | 38 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
