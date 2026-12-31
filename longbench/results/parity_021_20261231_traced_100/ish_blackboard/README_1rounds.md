# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`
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
| **`ish_blackboard`** | **57.0%** (57/100) | 100.0% | 11.1 | 52,719 | 10260.0 ms | 10152.9 ms | 107.1 ms | 5.3 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish_blackboard` (57.0%)
- **Mean tokens**: `ish_blackboard` (52,719)
- **Mean wall time**: `ish_blackboard` (10260.0 ms)
- **Mean model time**: `ish_blackboard` (10152.9 ms)
- **Mean agent + tool residual**: `ish_blackboard` (107.1 ms)
- **Tool use rate**: `ish_blackboard` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ec3d1d` | Single-Document QA | `ish_blackboard` | B | ✅ | 5 | 3 | 7,420 | 3933 | 3914 | 19 |
| 1 | `6725dc28` | Long In-context Lear | `ish_blackboard` | D | ✅ | 9 | 10 | 81,071 | 16921 | 16868 | 53 |
| 1 | `66ecfe1e` | Single-Document QA | `ish_blackboard` | C | ❌ | 10 | 5 | 24,544 | 7576 | 7533 | 43 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish_blackboard` | D | ✅ | 12 | 3 | 10,457 | 5259 | 5238 | 21 |
| 1 | `6723a1cc` | Single-Document QA | `ish_blackboard` | D | ✅ | 12 | 4 | 52,081 | 6897 | 6838 | 59 |
| 1 | `6724c788` | Long Structured Data | `ish_blackboard` | B | ✅ | 26 | 12 | 168,648 | 21878 | 21653 | 226 |
| 1 | `66ebee0a` | Multi-Document QA | `ish_blackboard` | D | ❌ | 14 | 6 | 34,018 | 11381 | 11353 | 28 |
| 1 | `6725d977` | Long In-context Lear | `ish_blackboard` | A | ✅ | 59 | 20 | 153,777 | 45129 | 45036 | 93 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish_blackboard` | C | ✅ | 12 | 8 | 71,857 | 13284 | 13261 | 23 |
| 1 | `66f3e58c` | Multi-Document QA | `ish_blackboard` | B | ✅ | 15 | 5 | 23,210 | 13723 | 13627 | 96 |
| 1 | `6725e2fe` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 16,340 | 5230 | 5214 | 16 |
| 1 | `66f2a414` | Long Structured Data | `ish_blackboard` | B | ❌ | 4 | 3 | 13,947 | 3982 | 3909 | 73 |
| 1 | `66ee4c55` | Single-Document QA | `ish_blackboard` | D | ✅ | 15 | 7 | 75,727 | 12780 | 12637 | 144 |
| 1 | `66f4cd2c` | Single-Document QA | `ish_blackboard` | D | ✅ | 19 | 6 | 29,069 | 9679 | 9625 | 55 |
| 1 | `66f2c44e` | Multi-Document QA | `ish_blackboard` | C | ✅ | 10 | 4 | 58,490 | 8819 | 8748 | 71 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish_blackboard` | B | ✅ | 10 | 5 | 18,040 | 7294 | 7206 | 87 |
| 1 | `66fe8eb3` | Single-Document QA | `ish_blackboard` | D | ❌ | 11 | 4 | 16,999 | 7667 | 7646 | 21 |
| 1 | `6724631e` | Single-Document QA | `ish_blackboard` | D | ✅ | 16 | 5 | 89,734 | 11832 | 11699 | 133 |
| 1 | `66f2cacb` | Multi-Document QA | `ish_blackboard` | C | ✅ | 8 | 3 | 30,349 | 6087 | 6001 | 86 |
| 1 | `66ed3148` | Single-Document QA | `ish_blackboard` | B | ✅ | 9 | 7 | 50,327 | 8992 | 8959 | 32 |
| 1 | `66f016e6` | Multi-Document QA | `ish_blackboard` | D | ✅ | 15 | 5 | 27,193 | 9035 | 8969 | 66 |
| 1 | `67246903` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 3 | 28,774 | 6254 | 6193 | 62 |
| 1 | `66f618f1` | Single-Document QA | `ish_blackboard` | D | ❌ | 14 | 8 | 36,367 | 11411 | 11377 | 34 |
| 1 | `66f2a255` | Long In-context Lear | `ish_blackboard` | D | ✅ | 10 | 5 | 42,294 | 10032 | 9678 | 354 |
| 1 | `670fbae0` | Single-Document QA | `ish_blackboard` | A | ✅ | 17 | 10 | 370,246 | 23729 | 23649 | 80 |
