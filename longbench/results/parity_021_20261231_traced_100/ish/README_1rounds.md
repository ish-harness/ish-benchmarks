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
| **`ish`** | **60.0%** (60/100) | 100.0% | 12.0 | 51,113 | 12125.7 ms | 12089.2 ms | 36.5 ms | 6.0 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish` (60.0%)
- **Mean tokens**: `ish` (51,113)
- **Mean wall time**: `ish` (12125.7 ms)
- **Mean model time**: `ish` (12089.2 ms)
- **Mean agent + tool residual**: `ish` (36.5 ms)
- **Tool use rate**: `ish` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish` | A | ✅ | 11 | 4 | 17,108 | 6883 | 6796 | 87 |
| 1 | `66ec3d1d` | Single-Document QA | `ish` | B | ✅ | 8 | 3 | 7,387 | 4800 | 4774 | 26 |
| 1 | `6725dc28` | Long In-context Lear | `ish` | D | ✅ | 22 | 11 | 197,125 | 32000 | 31962 | 37 |
| 1 | `66ecfe1e` | Single-Document QA | `ish` | C | ❌ | 11 | 5 | 20,255 | 9821 | 9805 | 16 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish` | D | ✅ | 11 | 3 | 8,898 | 5525 | 5512 | 13 |
| 1 | `6723a1cc` | Single-Document QA | `ish` | D | ✅ | 11 | 4 | 43,777 | 8257 | 8228 | 29 |
| 1 | `6724c788` | Long Structured Data | `ish` | B | ✅ | 29 | 20 | 103,204 | 39454 | 39323 | 131 |
| 1 | `66ebee0a` | Multi-Document QA | `ish` | D | ❌ | 8 | 4 | 10,574 | 7116 | 7082 | 34 |
| 1 | `670fbae0` | Single-Document QA | `ish` | A | ✅ | 31 | 20 | 393,928 | 32368 | 32306 | 62 |
| 1 | `6725d977` | Long In-context Lear | `ish` | A | ✅ | 29 | 14 | 150,009 | 37674 | 37544 | 130 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish` | C | ❌ | 4 | 5 | 9,792 | 10541 | 10519 | 22 |
| 1 | `66f3e58c` | Multi-Document QA | `ish` | B | ✅ | 19 | 5 | 32,440 | 13717 | 13691 | 25 |
| 1 | `6725e2fe` | Single-Document QA | `ish` | D | ✅ | 8 | 3 | 22,790 | 5700 | 5676 | 24 |
| 1 | `66f2a414` | Long Structured Data | `ish` | B | ❌ | 5 | 3 | 13,541 | 4941 | 4912 | 29 |
| 1 | `66ee4c55` | Single-Document QA | `ish` | D | ✅ | 16 | 5 | 35,657 | 10434 | 10412 | 22 |
| 1 | `66f4cd2c` | Single-Document QA | `ish` | D | ✅ | 13 | 7 | 32,578 | 12534 | 12510 | 24 |
| 1 | `66f2c44e` | Multi-Document QA | `ish` | C | ✅ | 11 | 4 | 51,169 | 8868 | 8775 | 93 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish` | B | ✅ | 10 | 3 | 5,645 | 4948 | 4929 | 19 |
| 1 | `66fe8eb3` | Single-Document QA | `ish` | D | ❌ | 8 | 6 | 21,132 | 7953 | 7900 | 53 |
| 1 | `6724631e` | Single-Document QA | `ish` | D | ✅ | 5 | 3 | 14,137 | 7921 | 7904 | 17 |
| 1 | `66f2cacb` | Multi-Document QA | `ish` | C | ✅ | 10 | 5 | 68,520 | 8949 | 8921 | 29 |
| 1 | `66ed3148` | Single-Document QA | `ish` | B | ✅ | 11 | 6 | 28,759 | 11258 | 11212 | 46 |
| 1 | `66f016e6` | Multi-Document QA | `ish` | D | ✅ | 14 | 5 | 21,562 | 8685 | 8646 | 38 |
| 1 | `67246903` | Single-Document QA | `ish` | A | ✅ | 11 | 4 | 39,461 | 9635 | 9602 | 33 |
| 1 | `66f618f1` | Single-Document QA | `ish` | D | ❌ | 13 | 5 | 18,279 | 10472 | 10456 | 16 |
