# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by the configured reasoning model); **reasoning effort**: `medium`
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
| **`langchain_react`** | **58.0%** (58/100) | 100.0% | 12.6 | 55,631 | 13525.7 ms | 13413.8 ms | 112.0 ms | 6.2 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `langchain_react` (58.0%)
- **Mean tokens**: `langchain_react` (55,631)
- **Mean wall time**: `langchain_react` (13525.7 ms)
- **Mean model time**: `langchain_react` (13413.8 ms)
- **Mean agent + tool residual**: `langchain_react` (112.0 ms)
- **Tool use rate**: `langchain_react` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `langchain_react` | A | ✅ | 11 | 4 | 18,790 | 6304 | 6260 | 44 |
| 1 | `66ec3d1d` | Single-Document QA | `langchain_react` | B | ✅ | 9 | 4 | 12,430 | 7225 | 7181 | 44 |
| 1 | `6725dc28` | Long In-context Lear | `langchain_react` | D | ✅ | 20 | 9 | 143,096 | 26562 | 26469 | 93 |
| 1 | `66ecfe1e` | Single-Document QA | `langchain_react` | C | ❌ | 9 | 4 | 14,668 | 7240 | 7200 | 40 |
| 1 | `66fa7f1d` | Multi-Document QA | `langchain_react` | D | ✅ | 11 | 3 | 12,163 | 6025 | 5972 | 53 |
| 1 | `6723a1cc` | Single-Document QA | `langchain_react` | D | ✅ | 8 | 3 | 26,689 | 6389 | 6327 | 62 |
| 1 | `6724c788` | Long Structured Data | `langchain_react` | B | ❌ | 47 | 20 | 128,314 | 36610 | 36392 | 218 |
| 1 | `66ebee0a` | Multi-Document QA | `langchain_react` | D | ❌ | 8 | 4 | 12,513 | 9162 | 9111 | 51 |
| 1 | `670fbae0` | Single-Document QA | `langchain_react` | A | ❌ | 34 | 17 | 357,467 | 36350 | 36200 | 150 |
| 1 | `6725d977` | Long In-context Lear | `langchain_react` | A | ❌ | 31 | 17 | 182,180 | 43796 | 43658 | 138 |
| 1 | `671b3fa1` | Long-dialogue Histor | `langchain_react` | C | ✅ | 5 | 6 | 14,105 | 15051 | 15004 | 47 |
| 1 | `66f3e58c` | Multi-Document QA | `langchain_react` | B | ✅ | 17 | 4 | 20,056 | 11740 | 11621 | 119 |
| 1 | `6725e2fe` | Single-Document QA | `langchain_react` | D | ✅ | 9 | 3 | 23,871 | 5679 | 5632 | 47 |
| 1 | `66f2a414` | Long Structured Data | `langchain_react` | B | ❌ | 4 | 3 | 12,921 | 3730 | 3669 | 60 |
| 1 | `66ee4c55` | Single-Document QA | `langchain_react` | D | ✅ | 25 | 12 | 160,665 | 31377 | 31212 | 165 |
| 1 | `66f4cd2c` | Single-Document QA | `langchain_react` | D | ✅ | 16 | 5 | 18,706 | 11524 | 11455 | 70 |
| 1 | `66f2c44e` | Multi-Document QA | `langchain_react` | C | ✅ | 18 | 5 | 100,589 | 10020 | 9945 | 76 |
| 1 | `66ec3fa7` | Long In-context Lear | `langchain_react` | B | ✅ | 13 | 4 | 10,829 | 7938 | 7853 | 85 |
| 1 | `66fe8eb3` | Single-Document QA | `langchain_react` | D | ❌ | 7 | 4 | 8,550 | 6113 | 6074 | 38 |
| 1 | `6724631e` | Single-Document QA | `langchain_react` | D | ✅ | 20 | 12 | 311,583 | 23022 | 22861 | 160 |
| 1 | `66f2cacb` | Multi-Document QA | `langchain_react` | C | ✅ | 8 | 3 | 27,776 | 5432 | 5355 | 77 |
| 1 | `66ed3148` | Single-Document QA | `langchain_react` | B | ✅ | 9 | 5 | 22,053 | 8717 | 8667 | 49 |
| 1 | `66f016e6` | Multi-Document QA | `langchain_react` | D | ✅ | 20 | 6 | 32,826 | 11884 | 11632 | 251 |
| 1 | `67246903` | Single-Document QA | `langchain_react` | A | ✅ | 8 | 3 | 28,000 | 7362 | 7299 | 64 |
| 1 | `66f618f1` | Single-Document QA | `langchain_react` | D | ❌ | 13 | 5 | 16,004 | 15894 | 15847 | 47 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
