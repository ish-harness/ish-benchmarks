# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `<BENCHMARK_MODEL>` | **Temperature**: omitted (unsupported by the configured reasoning model); **reasoning effort**: `medium`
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
| **`deepagents`** | **55.0%** (55/100) | 100.0% | 10.9 | 72,588 | 16218.5 ms | 16047.5 ms | 171.0 ms | 7.8 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `deepagents` (55.0%)
- **Mean tokens**: `deepagents` (72,588)
- **Mean wall time**: `deepagents` (16218.5 ms)
- **Mean model time**: `deepagents` (16047.5 ms)
- **Mean agent + tool residual**: `deepagents` (171.0 ms)
- **Tool use rate**: `deepagents` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `deepagents` | A | ✅ | 10 | 5 | 28,917 | 10070 | 9981 | 89 |
| 1 | `66ec3d1d` | Single-Document QA | `deepagents` | B | ✅ | 9 | 4 | 15,501 | 10996 | 10913 | 83 |
| 1 | `6725dc28` | Long In-context Lear | `deepagents` | D | ❌ | 12 | 13 | 147,788 | 27322 | 27159 | 162 |
| 1 | `66ecfe1e` | Single-Document QA | `deepagents` | C | ❌ | 6 | 7 | 32,528 | 11354 | 11243 | 111 |
| 1 | `66fa7f1d` | Multi-Document QA | `deepagents` | D | ✅ | 12 | 4 | 16,782 | 7795 | 7714 | 81 |
| 1 | `6723a1cc` | Single-Document QA | `deepagents` | D | ✅ | 7 | 5 | 46,294 | 8546 | 8448 | 98 |
| 1 | `6724c788` | Long Structured Data | `deepagents` | B | ✅ | 66 | 19 | 198,774 | 50026 | 49705 | 320 |
| 1 | `66ebee0a` | Multi-Document QA | `deepagents` | D | ❌ | 9 | 5 | 27,626 | 11109 | 11015 | 94 |
| 1 | `670fbae0` | Single-Document QA | `deepagents` | A | ❌ | 23 | 15 | 234,009 | 25440 | 25006 | 434 |
| 1 | `6725d977` | Long In-context Lear | `deepagents` | A | ❌ | 19 | 20 | 108,652 | 35416 | 35181 | 235 |
| 1 | `671b3fa1` | Long-dialogue Histor | `deepagents` | C | ✅ | 5 | 6 | 26,281 | 19017 | 18926 | 91 |
| 1 | `66f3e58c` | Multi-Document QA | `deepagents` | B | ✅ | 17 | 4 | 25,118 | 11354 | 11240 | 114 |
| 1 | `6725e2fe` | Single-Document QA | `deepagents` | D | ✅ | 9 | 5 | 34,150 | 8904 | 8818 | 87 |
| 1 | `66f2a414` | Long Structured Data | `deepagents` | B | ❌ | 3 | 4 | 19,020 | 5644 | 5540 | 105 |
| 1 | `66ee4c55` | Single-Document QA | `deepagents` | D | ✅ | 20 | 19 | 237,168 | 41686 | 41412 | 274 |
| 1 | `66f4cd2c` | Single-Document QA | `deepagents` | D | ✅ | 7 | 8 | 29,101 | 12420 | 12294 | 126 |
| 1 | `66f2c44e` | Multi-Document QA | `deepagents` | C | ✅ | 10 | 11 | 156,473 | 27380 | 27219 | 161 |
| 1 | `66ec3fa7` | Long In-context Lear | `deepagents` | B | ✅ | 13 | 5 | 21,001 | 8848 | 8725 | 123 |
| 1 | `66fe8eb3` | Single-Document QA | `deepagents` | D | ❌ | 5 | 6 | 28,238 | 9135 | 9045 | 90 |
| 1 | `6724631e` | Single-Document QA | `deepagents` | D | ✅ | 5 | 6 | 40,656 | 11197 | 11060 | 138 |
| 1 | `66f2cacb` | Multi-Document QA | `deepagents` | C | ✅ | 10 | 5 | 61,663 | 12858 | 12725 | 133 |
| 1 | `66ed3148` | Single-Document QA | `deepagents` | B | ❌ | 6 | 4 | 19,957 | 6744 | 6662 | 82 |
| 1 | `66f016e6` | Multi-Document QA | `deepagents` | D | ✅ | 16 | 8 | 50,317 | 14519 | 14382 | 137 |
| 1 | `67246903` | Single-Document QA | `deepagents` | A | ✅ | 9 | 4 | 41,655 | 9461 | 9363 | 98 |
| 1 | `66f618f1` | Single-Document QA | `deepagents` | D | ❌ | 11 | 6 | 34,070 | 10197 | 10100 | 97 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
