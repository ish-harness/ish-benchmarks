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
| **`google_adk`** | **53.0%** (53/100) | 100.0% | 13.6 | 42,306 | 13174.3 ms | 13137.9 ms | 36.5 ms | 5.5 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `google_adk` (53.0%)
- **Mean tokens**: `google_adk` (42,306)
- **Mean wall time**: `google_adk` (13174.3 ms)
- **Mean model time**: `google_adk` (13137.9 ms)
- **Mean agent + tool residual**: `google_adk` (36.5 ms)
- **Tool use rate**: `google_adk` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `google_adk` | A | ✅ | 12 | 4 | 14,654 | 6769 | 6744 | 25 |
| 1 | `66ec3d1d` | Single-Document QA | `google_adk` | B | ✅ | 9 | 4 | 11,759 | 8007 | 7982 | 24 |
| 1 | `6725dc28` | Long In-context Lear | `google_adk` | D | ✅ | 20 | 7 | 115,319 | 29720 | 29691 | 29 |
| 1 | `66ecfe1e` | Single-Document QA | `google_adk` | C | ❌ | 8 | 3 | 8,347 | 5668 | 5645 | 22 |
| 1 | `66fa7f1d` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 3 | 9,246 | 8660 | 8637 | 23 |
| 1 | `6723a1cc` | Single-Document QA | `google_adk` | D | ✅ | 5 | 3 | 20,030 | 5595 | 5581 | 14 |
| 1 | `6724c788` | Long Structured Data | `google_adk` | B | ✅ | 38 | 15 | 83,690 | 39130 | 39097 | 33 |
| 1 | `66ebee0a` | Multi-Document QA | `google_adk` | D | ❌ | 12 | 5 | 19,300 | 10885 | 10862 | 24 |
| 1 | `670fbae0` | Single-Document QA | `google_adk` | A | ❌ | 23 | 10 | 87,641 | 16742 | 16699 | 42 |
| 1 | `6725d977` | Long In-context Lear | `google_adk` | A | ✅ | 33 | 12 | 71,168 | 42552 | 42505 | 46 |
| 1 | `671b3fa1` | Long-dialogue Histor | `google_adk` | C | ✅ | 10 | 8 | 16,779 | 14883 | 14846 | 36 |
| 1 | `66f3e58c` | Multi-Document QA | `google_adk` | B | ✅ | 19 | 4 | 22,349 | 11234 | 11212 | 22 |
| 1 | `6725e2fe` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 24,914 | 9180 | 9160 | 20 |
| 1 | `66f2a414` | Long Structured Data | `google_adk` | B | ❌ | 5 | 3 | 12,204 | 5277 | 5259 | 18 |
| 1 | `66ee4c55` | Single-Document QA | `google_adk` | D | ✅ | 24 | 8 | 75,959 | 20421 | 20387 | 34 |
| 1 | `66f4cd2c` | Single-Document QA | `google_adk` | D | ✅ | 9 | 4 | 9,160 | 6926 | 6904 | 22 |
| 1 | `66f2c44e` | Multi-Document QA | `google_adk` | C | ✅ | 10 | 4 | 41,926 | 8609 | 8589 | 20 |
| 1 | `66ec3fa7` | Long In-context Lear | `google_adk` | B | ✅ | 9 | 3 | 5,991 | 4705 | 4687 | 18 |
| 1 | `66fe8eb3` | Single-Document QA | `google_adk` | D | ❌ | 8 | 5 | 14,943 | 13694 | 13672 | 23 |
| 1 | `6724631e` | Single-Document QA | `google_adk` | D | ✅ | 17 | 7 | 115,443 | 15608 | 15580 | 27 |
| 1 | `66f2cacb` | Multi-Document QA | `google_adk` | C | ✅ | 8 | 3 | 27,028 | 5768 | 5751 | 17 |
| 1 | `66ed3148` | Single-Document QA | `google_adk` | B | ✅ | 8 | 6 | 25,718 | 8529 | 8503 | 26 |
| 1 | `66f016e6` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 4 | 17,832 | 7484 | 7464 | 20 |
| 1 | `67246903` | Single-Document QA | `google_adk` | A | ✅ | 13 | 5 | 74,249 | 11684 | 11661 | 22 |
| 1 | `66f618f1` | Single-Document QA | `google_adk` | D | ❌ | 12 | 4 | 11,895 | 7329 | 7306 | 23 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
