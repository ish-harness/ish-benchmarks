# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`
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
| **`google_adk`** | **56.0%** (56/100) | 100.0% | 13.1 | 49,807 | 12327.7 ms | 12292.0 ms | 35.7 ms | 5.6 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `google_adk` (56.0%)
- **Mean tokens**: `google_adk` (49,807)
- **Mean wall time**: `google_adk` (12327.7 ms)
- **Mean model time**: `google_adk` (12292.0 ms)
- **Mean agent + tool residual**: `google_adk` (35.7 ms)
- **Tool use rate**: `google_adk` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `google_adk` | A | ✅ | 12 | 5 | 23,375 | 7707 | 7686 | 20 |
| 1 | `66ec3d1d` | Single-Document QA | `google_adk` | B | ✅ | 9 | 4 | 11,818 | 7243 | 7226 | 17 |
| 1 | `6725dc28` | Long In-context Lear | `google_adk` | D | ✅ | 18 | 10 | 135,460 | 28169 | 28137 | 32 |
| 1 | `66ecfe1e` | Single-Document QA | `google_adk` | C | ❌ | 9 | 4 | 13,465 | 7093 | 7072 | 21 |
| 1 | `66fa7f1d` | Multi-Document QA | `google_adk` | D | ✅ | 12 | 3 | 9,267 | 8302 | 8286 | 16 |
| 1 | `6723a1cc` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 25,891 | 4990 | 4974 | 16 |
| 1 | `6724c788` | Long Structured Data | `google_adk` | B | ✅ | 66 | 18 | 140,030 | 37883 | 37803 | 80 |
| 1 | `66ebee0a` | Multi-Document QA | `google_adk` | D | ❌ | 12 | 5 | 19,830 | 10117 | 10097 | 20 |
| 1 | `670fbae0` | Single-Document QA | `google_adk` | A | ❌ | 29 | 9 | 103,782 | 15278 | 15247 | 31 |
| 1 | `6725d977` | Long In-context Lear | `google_adk` | A | ❌ | 17 | 7 | 18,575 | 20987 | 20964 | 23 |
| 1 | `671b3fa1` | Long-dialogue Histor | `google_adk` | C | ❌ | 26 | 20 | 0 | 38432 | 38377 | 55 |
| 1 | `66f3e58c` | Multi-Document QA | `google_adk` | B | ✅ | 22 | 5 | 29,895 | 12770 | 12745 | 25 |
| 1 | `6725e2fe` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 22,874 | 5873 | 5852 | 21 |
| 1 | `66f2a414` | Long Structured Data | `google_adk` | B | ❌ | 4 | 3 | 10,173 | 3812 | 3797 | 15 |
| 1 | `66ee4c55` | Single-Document QA | `google_adk` | D | ✅ | 14 | 5 | 33,980 | 8199 | 8181 | 19 |
| 1 | `66f4cd2c` | Single-Document QA | `google_adk` | D | ✅ | 8 | 3 | 7,752 | 5127 | 5111 | 17 |
| 1 | `66f2c44e` | Multi-Document QA | `google_adk` | C | ✅ | 13 | 5 | 61,968 | 7697 | 7665 | 31 |
| 1 | `66ec3fa7` | Long In-context Lear | `google_adk` | B | ✅ | 16 | 5 | 15,447 | 9464 | 9443 | 21 |
| 1 | `66fe8eb3` | Single-Document QA | `google_adk` | D | ❌ | 4 | 3 | 5,043 | 3906 | 3887 | 18 |
| 1 | `6724631e` | Single-Document QA | `google_adk` | D | ✅ | 12 | 4 | 52,541 | 10074 | 10057 | 17 |
| 1 | `66f2cacb` | Multi-Document QA | `google_adk` | C | ✅ | 8 | 3 | 27,167 | 5855 | 5833 | 22 |
| 1 | `66ed3148` | Single-Document QA | `google_adk` | B | ✅ | 12 | 5 | 29,632 | 9208 | 9191 | 17 |
| 1 | `66f016e6` | Multi-Document QA | `google_adk` | D | ✅ | 13 | 4 | 14,405 | 10239 | 10220 | 18 |
| 1 | `67246903` | Single-Document QA | `google_adk` | A | ✅ | 8 | 4 | 32,516 | 7110 | 7092 | 18 |
| 1 | `66f618f1` | Single-Document QA | `google_adk` | D | ❌ | 13 | 6 | 19,069 | 9803 | 9782 | 21 |
