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
| **`ish_blackboard`** | **57.0%** (57/100) | 99.0% | 9.8 | 49,548 | 13469.4 ms | 13276.8 ms | 192.5 ms | 4.7 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish_blackboard` (57.0%)
- **Mean tokens**: `ish_blackboard` (49,548)
- **Mean wall time**: `ish_blackboard` (13469.4 ms)
- **Mean model time**: `ish_blackboard` (13276.8 ms)
- **Mean agent + tool residual**: `ish_blackboard` (192.5 ms)
- **Tool use rate**: `ish_blackboard` (99.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 4 | 18,984 | 12526 | 12498 | 29 |
| 1 | `66ec3d1d` | Single-Document QA | `ish_blackboard` | B | ✅ | 8 | 3 | 8,587 | 7158 | 7102 | 56 |
| 1 | `6725dc28` | Long In-context Lear | `ish_blackboard` | D | ✅ | 7 | 4 | 22,848 | 9139 | 9058 | 81 |
| 1 | `66ecfe1e` | Single-Document QA | `ish_blackboard` | C | ❌ | 9 | 4 | 13,571 | 8261 | 8203 | 58 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish_blackboard` | D | ✅ | 11 | 3 | 10,176 | 6739 | 6690 | 49 |
| 1 | `6723a1cc` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 12,046 | 5117 | 5050 | 67 |
| 1 | `6724c788` | Long Structured Data | `ish_blackboard` | B | ✅ | 4 | 5 | 198,959 | 8384 | 8206 | 177 |
| 1 | `66ebee0a` | Multi-Document QA | `ish_blackboard` | D | ❌ | 8 | 5 | 22,076 | 14073 | 14019 | 54 |
| 1 | `670fbae0` | Single-Document QA | `ish_blackboard` | A | ❌ | 30 | 10 | 101,338 | 18772 | 18648 | 124 |
| 1 | `6725d977` | Long In-context Lear | `ish_blackboard` | A | ❌ | 26 | 10 | 68,477 | 30772 | 30675 | 97 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish_blackboard` | C | ✅ | 8 | 4 | 14,366 | 8216 | 8171 | 45 |
| 1 | `66f3e58c` | Multi-Document QA | `ish_blackboard` | B | ✅ | 15 | 5 | 19,917 | 13933 | 13825 | 108 |
| 1 | `6725e2fe` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 16,703 | 6470 | 6434 | 35 |
| 1 | `66f2a414` | Long Structured Data | `ish_blackboard` | B | ❌ | 2 | 3 | 5,828 | 7302 | 7220 | 82 |
| 1 | `66ee4c55` | Single-Document QA | `ish_blackboard` | D | ❌ | 8 | 5 | 49,055 | 12992 | 12794 | 198 |
| 1 | `66f4cd2c` | Single-Document QA | `ish_blackboard` | D | ✅ | 9 | 5 | 35,007 | 12050 | 11976 | 74 |
| 1 | `66f2c44e` | Multi-Document QA | `ish_blackboard` | C | ✅ | 7 | 3 | 23,147 | 7130 | 7019 | 112 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish_blackboard` | B | ✅ | 8 | 4 | 9,108 | 7378 | 7280 | 98 |
| 1 | `66fe8eb3` | Single-Document QA | `ish_blackboard` | D | ❌ | 4 | 3 | 5,032 | 5858 | 5819 | 38 |
| 1 | `6724631e` | Single-Document QA | `ish_blackboard` | D | ✅ | 8 | 3 | 30,084 | 9588 | 9483 | 105 |
| 1 | `66f2cacb` | Multi-Document QA | `ish_blackboard` | C | ✅ | 8 | 3 | 29,273 | 6538 | 6402 | 135 |
| 1 | `66ed3148` | Single-Document QA | `ish_blackboard` | B | ❌ | 6 | 3 | 10,926 | 4785 | 4720 | 66 |
| 1 | `66f016e6` | Multi-Document QA | `ish_blackboard` | D | ✅ | 14 | 5 | 24,903 | 13213 | 13114 | 98 |
| 1 | `67246903` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 3 | 29,074 | 7356 | 7245 | 112 |
| 1 | `66f618f1` | Single-Document QA | `ish_blackboard` | D | ❌ | 11 | 4 | 14,371 | 8676 | 8625 | 51 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
