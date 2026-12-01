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
| **`google_adk`** | **53.0%** (53/100) | 100.0% | 13.1 | 52,709 | 14320.8 ms | 14283.4 ms | 37.4 ms | 5.5 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `google_adk` (53.0%)
- **Mean tokens**: `google_adk` (52,709)
- **Mean wall time**: `google_adk` (14320.8 ms)
- **Mean model time**: `google_adk` (14283.4 ms)
- **Mean agent + tool residual**: `google_adk` (37.4 ms)
- **Tool use rate**: `google_adk` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `google_adk` | A | ✅ | 9 | 4 | 13,577 | 7948 | 7926 | 22 |
| 1 | `66ec3d1d` | Single-Document QA | `google_adk` | B | ✅ | 9 | 4 | 11,955 | 9157 | 9133 | 24 |
| 1 | `6725dc28` | Long In-context Lear | `google_adk` | D | ❌ | 20 | 7 | 114,673 | 31347 | 31311 | 35 |
| 1 | `66ecfe1e` | Single-Document QA | `google_adk` | C | ❌ | 9 | 4 | 13,467 | 8732 | 8706 | 26 |
| 1 | `66fa7f1d` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 3 | 8,707 | 6232 | 6211 | 21 |
| 1 | `6723a1cc` | Single-Document QA | `google_adk` | D | ✅ | 4 | 2 | 9,717 | 4401 | 4385 | 16 |
| 1 | `6724c788` | Long Structured Data | `google_adk` | B | ❌ | 52 | 20 | 0 | 55191 | 55108 | 83 |
| 1 | `66ebee0a` | Multi-Document QA | `google_adk` | D | ❌ | 9 | 5 | 16,238 | 11153 | 11128 | 25 |
| 1 | `670fbae0` | Single-Document QA | `google_adk` | A | ❌ | 26 | 8 | 70,308 | 17098 | 17065 | 33 |
| 1 | `6725d977` | Long In-context Lear | `google_adk` | A | ✅ | 36 | 17 | 152,101 | 94799 | 94727 | 72 |
| 1 | `671b3fa1` | Long-dialogue Histor | `google_adk` | C | ✅ | 5 | 6 | 11,995 | 16633 | 16603 | 29 |
| 1 | `66f3e58c` | Multi-Document QA | `google_adk` | B | ✅ | 20 | 5 | 28,954 | 12400 | 12376 | 24 |
| 1 | `6725e2fe` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 24,790 | 5509 | 5489 | 20 |
| 1 | `66f2a414` | Long Structured Data | `google_adk` | B | ❌ | 5 | 3 | 12,390 | 6016 | 5995 | 21 |
| 1 | `66ee4c55` | Single-Document QA | `google_adk` | D | ✅ | 12 | 7 | 51,911 | 15408 | 15378 | 30 |
| 1 | `66f4cd2c` | Single-Document QA | `google_adk` | D | ✅ | 11 | 6 | 14,483 | 8702 | 8673 | 29 |
| 1 | `66f2c44e` | Multi-Document QA | `google_adk` | C | ✅ | 8 | 4 | 30,956 | 7529 | 7508 | 22 |
| 1 | `66ec3fa7` | Long In-context Lear | `google_adk` | B | ✅ | 14 | 5 | 13,681 | 8279 | 8254 | 26 |
| 1 | `66fe8eb3` | Single-Document QA | `google_adk` | D | ❌ | 6 | 3 | 5,999 | 4838 | 4814 | 25 |
| 1 | `6724631e` | Single-Document QA | `google_adk` | D | ✅ | 33 | 10 | 322,294 | 34765 | 34730 | 35 |
| 1 | `66f2cacb` | Multi-Document QA | `google_adk` | C | ✅ | 12 | 4 | 48,959 | 7908 | 7873 | 35 |
| 1 | `66ed3148` | Single-Document QA | `google_adk` | B | ❌ | 8 | 4 | 14,051 | 6473 | 6451 | 23 |
| 1 | `66f016e6` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 4 | 14,521 | 8324 | 8302 | 22 |
| 1 | `67246903` | Single-Document QA | `google_adk` | A | ✅ | 7 | 3 | 25,103 | 7432 | 7410 | 22 |
| 1 | `66f618f1` | Single-Document QA | `google_adk` | D | ❌ | 8 | 3 | 5,601 | 6734 | 6706 | 28 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
