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
| **`langchain_react`** | **60.0%** (60/100) | 100.0% | 13.4 | 54,846 | 13767.3 ms | 13651.6 ms | 115.7 ms | 6.1 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `langchain_react` (60.0%)
- **Mean tokens**: `langchain_react` (54,846)
- **Mean wall time**: `langchain_react` (13767.3 ms)
- **Mean model time**: `langchain_react` (13651.6 ms)
- **Mean agent + tool residual**: `langchain_react` (115.7 ms)
- **Tool use rate**: `langchain_react` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `langchain_react` | A | ✅ | 10 | 4 | 13,231 | 6389 | 6344 | 45 |
| 1 | `66ec3d1d` | Single-Document QA | `langchain_react` | B | ✅ | 8 | 3 | 7,646 | 5625 | 5586 | 39 |
| 1 | `6725dc28` | Long In-context Lear | `langchain_react` | D | ✅ | 17 | 15 | 234,728 | 41796 | 41666 | 129 |
| 1 | `66ecfe1e` | Single-Document QA | `langchain_react` | C | ❌ | 7 | 4 | 15,483 | 7717 | 7649 | 69 |
| 1 | `66fa7f1d` | Multi-Document QA | `langchain_react` | D | ✅ | 11 | 3 | 10,707 | 6488 | 6449 | 38 |
| 1 | `6723a1cc` | Single-Document QA | `langchain_react` | D | ✅ | 9 | 4 | 43,548 | 6576 | 6522 | 54 |
| 1 | `6724c788` | Long Structured Data | `langchain_react` | B | ✅ | 62 | 16 | 132,453 | 39251 | 39018 | 233 |
| 1 | `66ebee0a` | Multi-Document QA | `langchain_react` | D | ❌ | 8 | 5 | 18,486 | 10679 | 10622 | 58 |
| 1 | `670fbae0` | Single-Document QA | `langchain_react` | A | ✅ | 33 | 18 | 378,764 | 37657 | 37508 | 149 |
| 1 | `6725d977` | Long In-context Lear | `langchain_react` | A | ❌ | 52 | 20 | 216,506 | 50069 | 49884 | 185 |
| 1 | `671b3fa1` | Long-dialogue Histor | `langchain_react` | C | ✅ | 6 | 7 | 17,988 | 14178 | 14117 | 61 |
| 1 | `66f3e58c` | Multi-Document QA | `langchain_react` | B | ✅ | 24 | 7 | 43,642 | 15251 | 15147 | 103 |
| 1 | `6725e2fe` | Single-Document QA | `langchain_react` | D | ✅ | 8 | 3 | 23,989 | 5292 | 5253 | 39 |
| 1 | `66f2a414` | Long Structured Data | `langchain_react` | B | ❌ | 5 | 4 | 18,733 | 7058 | 6985 | 73 |
| 1 | `66ee4c55` | Single-Document QA | `langchain_react` | D | ✅ | 23 | 8 | 87,971 | 18480 | 18335 | 145 |
| 1 | `66f4cd2c` | Single-Document QA | `langchain_react` | D | ✅ | 11 | 4 | 10,795 | 7685 | 7609 | 75 |
| 1 | `66f2c44e` | Multi-Document QA | `langchain_react` | C | ✅ | 14 | 7 | 125,437 | 18602 | 18511 | 91 |
| 1 | `66ec3fa7` | Long In-context Lear | `langchain_react` | B | ✅ | 12 | 4 | 8,736 | 7933 | 7852 | 81 |
| 1 | `66fe8eb3` | Single-Document QA | `langchain_react` | D | ❌ | 9 | 5 | 14,847 | 7485 | 7439 | 46 |
| 1 | `6724631e` | Single-Document QA | `langchain_react` | D | ✅ | 27 | 10 | 313,408 | 24634 | 24485 | 148 |
| 1 | `66f2cacb` | Multi-Document QA | `langchain_react` | C | ✅ | 14 | 6 | 83,609 | 12641 | 12561 | 80 |
| 1 | `66ed3148` | Single-Document QA | `langchain_react` | B | ✅ | 10 | 9 | 85,020 | 23789 | 23707 | 82 |
| 1 | `66f016e6` | Multi-Document QA | `langchain_react` | D | ✅ | 12 | 4 | 13,410 | 6562 | 6505 | 57 |
| 1 | `67246903` | Single-Document QA | `langchain_react` | A | ❌ | 8 | 3 | 27,463 | 6924 | 6866 | 58 |
| 1 | `66f618f1` | Single-Document QA | `langchain_react` | D | ❌ | 13 | 5 | 14,653 | 8101 | 8053 | 48 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
