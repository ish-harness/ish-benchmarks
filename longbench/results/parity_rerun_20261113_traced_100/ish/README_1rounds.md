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
| **`ish`** | **52.0%** (52/100) | 100.0% | 11.2 | 33,032 | 12568.1 ms | 12508.2 ms | 59.9 ms | 5.0 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish` (52.0%)
- **Mean tokens**: `ish` (33,032)
- **Mean wall time**: `ish` (12568.1 ms)
- **Mean model time**: `ish` (12508.2 ms)
- **Mean agent + tool residual**: `ish` (59.9 ms)
- **Tool use rate**: `ish` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish` | A | ✅ | 11 | 4 | 17,580 | 8388 | 8360 | 28 |
| 1 | `66ec3d1d` | Single-Document QA | `ish` | B | ✅ | 9 | 4 | 11,390 | 6969 | 6945 | 24 |
| 1 | `6725dc28` | Long In-context Lear | `ish` | D | ❌ | 8 | 7 | 52,511 | 37273 | 37227 | 46 |
| 1 | `66ecfe1e` | Single-Document QA | `ish` | C | ❌ | 8 | 5 | 12,601 | 11065 | 11021 | 44 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish` | D | ✅ | 6 | 3 | 4,906 | 8939 | 8918 | 21 |
| 1 | `6723a1cc` | Single-Document QA | `ish` | D | ✅ | 7 | 3 | 22,299 | 6150 | 6099 | 51 |
| 1 | `6724c788` | Long Structured Data | `ish` | B | ❌ | 32 | 13 | 64,041 | 35010 | 34902 | 108 |
| 1 | `66ebee0a` | Multi-Document QA | `ish` | D | ❌ | 13 | 5 | 21,443 | 13068 | 13004 | 64 |
| 1 | `670fbae0` | Single-Document QA | `ish` | A | ✅ | 34 | 11 | 120,652 | 28365 | 28288 | 77 |
| 1 | `6725d977` | Long In-context Lear | `ish` | A | ❌ | 16 | 8 | 26,740 | 24819 | 24763 | 57 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish` | C | ✅ | 10 | 8 | 20,719 | 20364 | 20333 | 31 |
| 1 | `66f3e58c` | Multi-Document QA | `ish` | B | ✅ | 15 | 4 | 16,360 | 9631 | 9559 | 72 |
| 1 | `6725e2fe` | Single-Document QA | `ish` | D | ✅ | 9 | 3 | 23,578 | 6724 | 6704 | 19 |
| 1 | `66f2a414` | Long Structured Data | `ish` | B | ❌ | 3 | 2 | 5,676 | 4357 | 4299 | 58 |
| 1 | `66ee4c55` | Single-Document QA | `ish` | D | ✅ | 18 | 6 | 51,806 | 16194 | 16093 | 102 |
| 1 | `66f4cd2c` | Single-Document QA | `ish` | D | ✅ | 13 | 5 | 12,768 | 9743 | 9673 | 70 |
| 1 | `66f2c44e` | Multi-Document QA | `ish` | C | ✅ | 6 | 3 | 22,180 | 6655 | 6589 | 67 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish` | B | ✅ | 10 | 4 | 8,921 | 8144 | 8079 | 66 |
| 1 | `66fe8eb3` | Single-Document QA | `ish` | D | ❌ | 10 | 5 | 15,180 | 9591 | 9568 | 24 |
| 1 | `6724631e` | Single-Document QA | `ish` | D | ✅ | 12 | 4 | 52,141 | 13821 | 13726 | 94 |
| 1 | `66f2cacb` | Multi-Document QA | `ish` | C | ✅ | 8 | 3 | 27,231 | 7021 | 6953 | 68 |
| 1 | `66ed3148` | Single-Document QA | `ish` | B | ✅ | 9 | 4 | 20,783 | 10470 | 10438 | 32 |
| 1 | `66f016e6` | Multi-Document QA | `ish` | D | ✅ | 8 | 3 | 9,317 | 6544 | 6495 | 48 |
| 1 | `67246903` | Single-Document QA | `ish` | A | ✅ | 13 | 5 | 67,727 | 16773 | 16696 | 77 |
| 1 | `66f618f1` | Single-Document QA | `ish` | D | ❌ | 9 | 4 | 11,321 | 12729 | 12690 | 39 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
