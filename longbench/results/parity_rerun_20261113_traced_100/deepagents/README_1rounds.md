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
| **`deepagents`** | **57.0%** (57/100) | 100.0% | 10.8 | 71,450 | 16970.9 ms | 16799.7 ms | 171.2 ms | 7.7 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `deepagents` (57.0%)
- **Mean tokens**: `deepagents` (71,450)
- **Mean wall time**: `deepagents` (16970.9 ms)
- **Mean model time**: `deepagents` (16799.7 ms)
- **Mean agent + tool residual**: `deepagents` (171.2 ms)
- **Tool use rate**: `deepagents` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `deepagents` | A | ✅ | 8 | 6 | 32,656 | 9880 | 9785 | 95 |
| 1 | `66ec3d1d` | Single-Document QA | `deepagents` | B | ✅ | 9 | 4 | 15,585 | 8311 | 8223 | 88 |
| 1 | `6725dc28` | Long In-context Lear | `deepagents` | D | ❌ | 11 | 13 | 134,491 | 27135 | 26957 | 177 |
| 1 | `66ecfe1e` | Single-Document QA | `deepagents` | C | ❌ | 8 | 7 | 46,186 | 18420 | 18300 | 121 |
| 1 | `66fa7f1d` | Multi-Document QA | `deepagents` | D | ✅ | 11 | 4 | 17,131 | 8925 | 8845 | 80 |
| 1 | `6723a1cc` | Single-Document QA | `deepagents` | D | ✅ | 4 | 3 | 17,417 | 7512 | 7421 | 91 |
| 1 | `6724c788` | Long Structured Data | `deepagents` | B | ✅ | 66 | 19 | 197,987 | 52958 | 52635 | 323 |
| 1 | `66ebee0a` | Multi-Document QA | `deepagents` | D | ❌ | 9 | 5 | 25,354 | 11136 | 11046 | 89 |
| 1 | `670fbae0` | Single-Document QA | `deepagents` | A | ❌ | 26 | 20 | 357,275 | 34178 | 33925 | 253 |
| 1 | `6725d977` | Long In-context Lear | `deepagents` | A | ✅ | 20 | 17 | 104,825 | 57811 | 57593 | 218 |
| 1 | `671b3fa1` | Long-dialogue Histor | `deepagents` | C | ✅ | 5 | 6 | 25,342 | 20133 | 20037 | 96 |
| 1 | `66f3e58c` | Multi-Document QA | `deepagents` | B | ✅ | 24 | 9 | 57,664 | 19168 | 19000 | 168 |
| 1 | `6725e2fe` | Single-Document QA | `deepagents` | D | ✅ | 6 | 4 | 32,214 | 8151 | 8073 | 78 |
| 1 | `66f2a414` | Long Structured Data | `deepagents` | B | ❌ | 4 | 3 | 15,277 | 5013 | 4912 | 102 |
| 1 | `66ee4c55` | Single-Document QA | `deepagents` | D | ✅ | 16 | 11 | 110,660 | 18944 | 18738 | 205 |
| 1 | `66f4cd2c` | Single-Document QA | `deepagents` | D | ✅ | 8 | 6 | 24,721 | 11432 | 11318 | 114 |
| 1 | `66f2c44e` | Multi-Document QA | `deepagents` | C | ✅ | 17 | 7 | 123,426 | 14590 | 14451 | 138 |
| 1 | `66ec3fa7` | Long In-context Lear | `deepagents` | B | ✅ | 12 | 10 | 37,901 | 13465 | 13292 | 174 |
| 1 | `66fe8eb3` | Single-Document QA | `deepagents` | D | ❌ | 6 | 7 | 41,290 | 9485 | 9382 | 103 |
| 1 | `6724631e` | Single-Document QA | `deepagents` | D | ✅ | 17 | 15 | 339,630 | 28965 | 28731 | 234 |
| 1 | `66f2cacb` | Multi-Document QA | `deepagents` | C | ✅ | 9 | 10 | 116,417 | 19787 | 19636 | 151 |
| 1 | `66ed3148` | Single-Document QA | `deepagents` | B | ✅ | 9 | 10 | 77,482 | 16987 | 16853 | 134 |
| 1 | `66f016e6` | Multi-Document QA | `deepagents` | D | ✅ | 22 | 7 | 53,237 | 18574 | 18434 | 140 |
| 1 | `67246903` | Single-Document QA | `deepagents` | A | ✅ | 6 | 4 | 34,929 | 8517 | 8417 | 100 |
| 1 | `66f618f1` | Single-Document QA | `deepagents` | D | ❌ | 11 | 6 | 30,784 | 10599 | 10504 | 96 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
