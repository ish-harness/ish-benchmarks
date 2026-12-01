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
| **`ish`** | **55.0%** (55/100) | 100.0% | 12.2 | 44,221 | 12794.5 ms | 12721.8 ms | 72.6 ms | 5.3 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish` (55.0%)
- **Mean tokens**: `ish` (44,221)
- **Mean wall time**: `ish` (12794.5 ms)
- **Mean model time**: `ish` (12721.8 ms)
- **Mean agent + tool residual**: `ish` (72.6 ms)
- **Tool use rate**: `ish` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish` | A | ✅ | 9 | 4 | 11,994 | 9579 | 9545 | 34 |
| 1 | `66ec3d1d` | Single-Document QA | `ish` | B | ✅ | 9 | 4 | 11,562 | 7559 | 7523 | 36 |
| 1 | `6725dc28` | Long In-context Lear | `ish` | D | ✅ | 16 | 14 | 148,135 | 29817 | 29738 | 79 |
| 1 | `66ecfe1e` | Single-Document QA | `ish` | C | ❌ | 13 | 6 | 30,977 | 12853 | 12801 | 52 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish` | D | ✅ | 12 | 3 | 8,676 | 6285 | 6252 | 33 |
| 1 | `6723a1cc` | Single-Document QA | `ish` | D | ✅ | 7 | 3 | 19,981 | 6139 | 6065 | 74 |
| 1 | `6724c788` | Long Structured Data | `ish` | B | ✅ | 37 | 13 | 68,100 | 31665 | 31546 | 119 |
| 1 | `66ebee0a` | Multi-Document QA | `ish` | D | ❌ | 9 | 5 | 15,521 | 11617 | 11570 | 47 |
| 1 | `670fbae0` | Single-Document QA | `ish` | A | ❌ | 35 | 12 | 183,369 | 23476 | 23386 | 90 |
| 1 | `6725d977` | Long In-context Lear | `ish` | A | ✅ | 39 | 20 | 202,229 | 80143 | 80022 | 121 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish` | C | ✅ | 10 | 7 | 16,827 | 15423 | 15379 | 43 |
| 1 | `66f3e58c` | Multi-Document QA | `ish` | B | ✅ | 14 | 4 | 15,705 | 11173 | 11087 | 85 |
| 1 | `6725e2fe` | Single-Document QA | `ish` | D | ✅ | 8 | 3 | 22,577 | 5514 | 5472 | 42 |
| 1 | `66f2a414` | Long Structured Data | `ish` | B | ❌ | 4 | 2 | 7,579 | 4726 | 4673 | 52 |
| 1 | `66ee4c55` | Single-Document QA | `ish` | D | ✅ | 18 | 7 | 65,898 | 17506 | 17381 | 125 |
| 1 | `66f4cd2c` | Single-Document QA | `ish` | D | ✅ | 13 | 5 | 12,863 | 9100 | 9038 | 62 |
| 1 | `66f2c44e` | Multi-Document QA | `ish` | C | ✅ | 10 | 4 | 43,856 | 10007 | 9935 | 72 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish` | B | ✅ | 10 | 4 | 9,699 | 6607 | 6531 | 76 |
| 1 | `66fe8eb3` | Single-Document QA | `ish` | D | ❌ | 6 | 5 | 15,119 | 9621 | 9578 | 43 |
| 1 | `6724631e` | Single-Document QA | `ish` | D | ✅ | 13 | 5 | 74,313 | 13796 | 13694 | 102 |
| 1 | `66f2cacb` | Multi-Document QA | `ish` | C | ✅ | 8 | 3 | 27,612 | 7371 | 7298 | 73 |
| 1 | `66ed3148` | Single-Document QA | `ish` | B | ❌ | 6 | 3 | 8,631 | 5615 | 5584 | 31 |
| 1 | `66f016e6` | Multi-Document QA | `ish` | D | ✅ | 15 | 5 | 18,637 | 9805 | 9733 | 72 |
| 1 | `67246903` | Single-Document QA | `ish` | A | ✅ | 13 | 5 | 72,547 | 11859 | 11788 | 70 |
| 1 | `66f618f1` | Single-Document QA | `ish` | D | ❌ | 10 | 5 | 18,712 | 10131 | 10088 | 42 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
