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
| **`google_adk`** | **60.0%** (60/100) | 100.0% | 13.7 | 51,135 | 13625.1 ms | 13585.3 ms | 39.9 ms | 5.7 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `google_adk` (60.0%)
- **Mean tokens**: `google_adk` (51,135)
- **Mean wall time**: `google_adk` (13625.1 ms)
- **Mean model time**: `google_adk` (13585.3 ms)
- **Mean agent + tool residual**: `google_adk` (39.9 ms)
- **Tool use rate**: `google_adk` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `google_adk` | A | ✅ | 7 | 3 | 10,376 | 5251 | 5231 | 20 |
| 1 | `66ec3d1d` | Single-Document QA | `google_adk` | B | ✅ | 9 | 4 | 11,882 | 8043 | 8007 | 37 |
| 1 | `6725dc28` | Long In-context Lear | `google_adk` | D | ✅ | 8 | 4 | 21,234 | 8082 | 8059 | 24 |
| 1 | `66ecfe1e` | Single-Document QA | `google_adk` | C | ❌ | 11 | 4 | 14,799 | 7332 | 7309 | 23 |
| 1 | `66fa7f1d` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 3 | 9,310 | 7632 | 7607 | 25 |
| 1 | `6723a1cc` | Single-Document QA | `google_adk` | D | ✅ | 5 | 3 | 20,065 | 6404 | 6383 | 21 |
| 1 | `6724c788` | Long Structured Data | `google_adk` | B | ❌ | 45 | 20 | 0 | 49162 | 49089 | 73 |
| 1 | `66ebee0a` | Multi-Document QA | `google_adk` | D | ❌ | 11 | 6 | 21,782 | 13787 | 13753 | 34 |
| 1 | `670fbae0` | Single-Document QA | `google_adk` | A | ✅ | 52 | 13 | 235,835 | 25673 | 25622 | 51 |
| 1 | `6725d977` | Long In-context Lear | `google_adk` | A | ✅ | 43 | 18 | 207,794 | 54043 | 53977 | 66 |
| 1 | `671b3fa1` | Long-dialogue Histor | `google_adk` | C | ✅ | 4 | 5 | 10,423 | 15956 | 15910 | 46 |
| 1 | `66f3e58c` | Multi-Document QA | `google_adk` | B | ✅ | 20 | 5 | 27,241 | 13358 | 13333 | 25 |
| 1 | `6725e2fe` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 23,951 | 4838 | 4676 | 161 |
| 1 | `66f2a414` | Long Structured Data | `google_adk` | B | ❌ | 6 | 3 | 15,953 | 4688 | 4668 | 20 |
| 1 | `66ee4c55` | Single-Document QA | `google_adk` | D | ✅ | 23 | 7 | 73,539 | 14926 | 14899 | 27 |
| 1 | `66f4cd2c` | Single-Document QA | `google_adk` | D | ✅ | 15 | 5 | 14,458 | 8520 | 8495 | 26 |
| 1 | `66f2c44e` | Multi-Document QA | `google_adk` | C | ✅ | 11 | 5 | 68,166 | 15220 | 15196 | 25 |
| 1 | `66ec3fa7` | Long In-context Lear | `google_adk` | B | ✅ | 11 | 5 | 12,095 | 7624 | 7604 | 20 |
| 1 | `66fe8eb3` | Single-Document QA | `google_adk` | D | ❌ | 10 | 6 | 18,726 | 7251 | 7219 | 31 |
| 1 | `6724631e` | Single-Document QA | `google_adk` | D | ✅ | 12 | 4 | 52,836 | 13751 | 13730 | 21 |
| 1 | `66f2cacb` | Multi-Document QA | `google_adk` | C | ✅ | 8 | 3 | 26,804 | 5259 | 5236 | 24 |
| 1 | `66ed3148` | Single-Document QA | `google_adk` | B | ✅ | 10 | 8 | 47,304 | 13329 | 13293 | 36 |
| 1 | `66f016e6` | Multi-Document QA | `google_adk` | D | ✅ | 14 | 4 | 14,310 | 17166 | 17138 | 29 |
| 1 | `67246903` | Single-Document QA | `google_adk` | A | ✅ | 8 | 3 | 27,750 | 8101 | 8078 | 23 |
| 1 | `66f618f1` | Single-Document QA | `google_adk` | D | ❌ | 15 | 7 | 27,435 | 14736 | 14702 | 34 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
