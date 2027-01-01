# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`
- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared 20-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.
- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.
- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.
- **Live Runs**: 100 across 1 round(s)
- **Failed runs**: 3; failed runs are scored incorrect and must be distinguished from completed answers.
- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.
- The selected first 100 items are canonical dataset rows (18 easy, 32 hard, 50 unknown; 14 long, 20 medium, 16 short, 50 unknown). Results describe this subset only.

## Summary Scorecard

| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`deepagents`** | **52.0%** (52/100) | 100.0% | 10.4 | 68,488 | 15110.6 ms | 14965.0 ms | 145.6 ms | 7.9 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `deepagents` (52.0%)
- **Mean tokens**: `deepagents` (68,488)
- **Mean wall time**: `deepagents` (15110.6 ms)
- **Mean model time**: `deepagents` (14965.0 ms)
- **Mean agent + tool residual**: `deepagents` (145.6 ms)
- **Tool use rate**: `deepagents` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `deepagents` | A | ✅ | 13 | 5 | 33,167 | 7888 | 7822 | 66 |
| 1 | `66ec3d1d` | Single-Document QA | `deepagents` | B | ✅ | 6 | 4 | 15,773 | 7245 | 7170 | 75 |
| 1 | `6725dc28` | Long In-context Lear | `deepagents` | D | ❌ | 13 | 14 | 198,756 | 38426 | 38309 | 117 |
| 1 | `66ecfe1e` | Single-Document QA | `deepagents` | C | ❌ | 7 | 6 | 33,205 | 11716 | 11652 | 64 |
| 1 | `66fa7f1d` | Multi-Document QA | `deepagents` | D | ✅ | 11 | 12 | 55,112 | 14973 | 14873 | 100 |
| 1 | `6723a1cc` | Single-Document QA | `deepagents` | D | ✅ | 5 | 4 | 21,834 | 7273 | 7215 | 58 |
| 1 | `6724c788` | Long Structured Data | `deepagents` | B | ❌ | 27 | 20 | 122,725 | 35805 | 35620 | 185 |
| 1 | `66ebee0a` | Multi-Document QA | `deepagents` | D | ❌ | 8 | 7 | 38,058 | 13772 | 13697 | 76 |
| 1 | `670fbae0` | Single-Document QA | `deepagents` | A | ❌ | 30 | 19 | 331,389 | 34226 | 34041 | 185 |
| 1 | `6725d977` | Long In-context Lear | `deepagents` | A | ❌ | 32 | 20 | 125,686 | 46387 | 46207 | 180 |
| 1 | `671b3fa1` | Long-dialogue Histor | `deepagents` | C | ✅ | 5 | 6 | 23,609 | 15885 | 15814 | 71 |
| 1 | `66f3e58c` | Multi-Document QA | `deepagents` | B | ✅ | 15 | 16 | 109,598 | 25499 | 25356 | 143 |
| 1 | `6725e2fe` | Single-Document QA | `deepagents` | D | ✅ | 5 | 4 | 20,495 | 6213 | 6157 | 56 |
| 1 | `66f2a414` | Long Structured Data | `deepagents` | B | ❌ | 6 | 4 | 28,375 | 6491 | 6438 | 53 |
| 1 | `66ee4c55` | Single-Document QA | `deepagents` | D | ✅ | 21 | 16 | 226,258 | 28135 | 27999 | 136 |
| 1 | `66f4cd2c` | Single-Document QA | `deepagents` | D | ✅ | 9 | 4 | 16,107 | 8002 | 7948 | 55 |
| 1 | `66f2c44e` | Multi-Document QA | `deepagents` | C | ✅ | 10 | 6 | 80,833 | 10652 | 10569 | 83 |
| 1 | `66ec3fa7` | Long In-context Lear | `deepagents` | B | ✅ | 11 | 5 | 20,213 | 8671 | 8600 | 71 |
| 1 | `66fe8eb3` | Single-Document QA | `deepagents` | D | ❌ | 8 | 4 | 19,133 | 6870 | 6816 | 54 |
| 1 | `6724631e` | Single-Document QA | `deepagents` | D | ✅ | 10 | 5 | 63,955 | 11347 | 11284 | 63 |
| 1 | `66f2cacb` | Multi-Document QA | `deepagents` | C | ✅ | 8 | 9 | 104,077 | 14822 | 14732 | 90 |
| 1 | `66ed3148` | Single-Document QA | `deepagents` | B | ✅ | 9 | 7 | 50,555 | 9952 | 9637 | 315 |
| 1 | `66f016e6` | Multi-Document QA | `deepagents` | D | ✅ | 17 | 7 | 53,058 | 15147 | 15065 | 82 |
| 1 | `67246903` | Single-Document QA | `deepagents` | A | ✅ | 7 | 5 | 52,306 | 10138 | 10075 | 63 |
| 1 | `66f618f1` | Single-Document QA | `deepagents` | D | ❌ | 12 | 7 | 34,293 | 13322 | 13245 | 78 |
