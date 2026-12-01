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
| **`ish_blackboard`** | **53.0%** (53/100) | 100.0% | 9.1 | 36,219 | 9851.5 ms | 9672.2 ms | 179.3 ms | 4.4 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `ish_blackboard` (53.0%)
- **Mean tokens**: `ish_blackboard` (36,219)
- **Mean wall time**: `ish_blackboard` (9851.5 ms)
- **Mean model time**: `ish_blackboard` (9672.2 ms)
- **Mean agent + tool residual**: `ish_blackboard` (179.3 ms)
- **Tool use rate**: `ish_blackboard` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `ish_blackboard` | A | ✅ | 10 | 4 | 15,939 | 7492 | 7423 | 69 |
| 1 | `66ec3d1d` | Single-Document QA | `ish_blackboard` | B | ❌ | 9 | 4 | 16,070 | 10044 | 9979 | 65 |
| 1 | `6725dc28` | Long In-context Lear | `ish_blackboard` | D | ✅ | 14 | 7 | 81,885 | 18739 | 18655 | 84 |
| 1 | `66ecfe1e` | Single-Document QA | `ish_blackboard` | C | ❌ | 5 | 5 | 36,624 | 8280 | 8220 | 60 |
| 1 | `66fa7f1d` | Multi-Document QA | `ish_blackboard` | D | ✅ | 11 | 3 | 10,512 | 6609 | 6558 | 51 |
| 1 | `6723a1cc` | Single-Document QA | `ish_blackboard` | D | ✅ | 9 | 3 | 30,281 | 5890 | 5791 | 99 |
| 1 | `6724c788` | Long Structured Data | `ish_blackboard` | B | ✅ | 2 | 2 | 190,147 | 3866 | 3762 | 104 |
| 1 | `66ebee0a` | Multi-Document QA | `ish_blackboard` | D | ❌ | 6 | 4 | 17,488 | 8618 | 8558 | 59 |
| 1 | `670fbae0` | Single-Document QA | `ish_blackboard` | A | ❌ | 15 | 5 | 23,899 | 8029 | 7892 | 137 |
| 1 | `6725d977` | Long In-context Lear | `ish_blackboard` | A | ✅ | 29 | 13 | 83,625 | 56979 | 56878 | 101 |
| 1 | `671b3fa1` | Long-dialogue Histor | `ish_blackboard` | C | ✅ | 8 | 4 | 10,637 | 8464 | 8422 | 43 |
| 1 | `66f3e58c` | Multi-Document QA | `ish_blackboard` | B | ✅ | 14 | 5 | 19,972 | 13010 | 12911 | 99 |
| 1 | `6725e2fe` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 12,316 | 4768 | 4732 | 36 |
| 1 | `66f2a414` | Long Structured Data | `ish_blackboard` | B | ❌ | 2 | 2 | 16,590 | 3105 | 3024 | 81 |
| 1 | `66ee4c55` | Single-Document QA | `ish_blackboard` | D | ✅ | 15 | 5 | 45,210 | 11549 | 11360 | 189 |
| 1 | `66f4cd2c` | Single-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 10,559 | 5915 | 5847 | 69 |
| 1 | `66f2c44e` | Multi-Document QA | `ish_blackboard` | C | ✅ | 5 | 4 | 25,448 | 7927 | 7850 | 78 |
| 1 | `66ec3fa7` | Long In-context Lear | `ish_blackboard` | B | ✅ | 8 | 3 | 6,924 | 5263 | 5169 | 94 |
| 1 | `66fe8eb3` | Single-Document QA | `ish_blackboard` | D | ❌ | 7 | 4 | 12,972 | 6829 | 6780 | 49 |
| 1 | `6724631e` | Single-Document QA | `ish_blackboard` | D | ✅ | 12 | 4 | 45,706 | 10529 | 10343 | 186 |
| 1 | `66f2cacb` | Multi-Document QA | `ish_blackboard` | C | ✅ | 7 | 5 | 81,289 | 8997 | 8903 | 94 |
| 1 | `66ed3148` | Single-Document QA | `ish_blackboard` | B | ❌ | 6 | 3 | 13,421 | 5104 | 5048 | 57 |
| 1 | `66f016e6` | Multi-Document QA | `ish_blackboard` | D | ✅ | 10 | 4 | 13,619 | 9925 | 9820 | 105 |
| 1 | `67246903` | Single-Document QA | `ish_blackboard` | A | ✅ | 8 | 3 | 29,136 | 6273 | 6159 | 114 |
| 1 | `66f618f1` | Single-Document QA | `ish_blackboard` | D | ❌ | 14 | 7 | 24,886 | 14242 | 14191 | 51 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
