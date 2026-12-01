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
| **`langchain_react`** | **60.0%** (60/100) | 100.0% | 13.2 | 52,012 | 13905.3 ms | 13793.7 ms | 111.6 ms | 6.2 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `langchain_react` (60.0%)
- **Mean tokens**: `langchain_react` (52,012)
- **Mean wall time**: `langchain_react` (13905.3 ms)
- **Mean model time**: `langchain_react` (13793.7 ms)
- **Mean agent + tool residual**: `langchain_react` (111.6 ms)
- **Tool use rate**: `langchain_react` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66ed910a` | Single-Document QA | `langchain_react` | A | ✅ | 12 | 5 | 22,317 | 8801 | 8753 | 48 |
| 1 | `66ec3d1d` | Single-Document QA | `langchain_react` | B | ✅ | 10 | 4 | 12,239 | 7535 | 7492 | 44 |
| 1 | `6725dc28` | Long In-context Lear | `langchain_react` | D | ❌ | 16 | 11 | 143,071 | 25025 | 24929 | 95 |
| 1 | `66ecfe1e` | Single-Document QA | `langchain_react` | C | ❌ | 8 | 3 | 8,124 | 7048 | 6999 | 49 |
| 1 | `66fa7f1d` | Multi-Document QA | `langchain_react` | D | ✅ | 12 | 3 | 9,172 | 5973 | 5931 | 42 |
| 1 | `6723a1cc` | Single-Document QA | `langchain_react` | D | ✅ | 9 | 4 | 45,486 | 8124 | 8062 | 62 |
| 1 | `6724c788` | Long Structured Data | `langchain_react` | B | ❌ | 26 | 20 | 79,278 | 40470 | 40298 | 172 |
| 1 | `66ebee0a` | Multi-Document QA | `langchain_react` | D | ❌ | 9 | 6 | 20,412 | 12241 | 12191 | 50 |
| 1 | `670fbae0` | Single-Document QA | `langchain_react` | A | ❌ | 32 | 15 | 229,027 | 37716 | 37583 | 134 |
| 1 | `6725d977` | Long In-context Lear | `langchain_react` | A | ✅ | 37 | 11 | 57,140 | 32722 | 32618 | 103 |
| 1 | `671b3fa1` | Long-dialogue Histor | `langchain_react` | C | ✅ | 6 | 7 | 21,131 | 18112 | 18061 | 52 |
| 1 | `66f3e58c` | Multi-Document QA | `langchain_react` | B | ✅ | 18 | 8 | 49,322 | 14638 | 14543 | 96 |
| 1 | `6725e2fe` | Single-Document QA | `langchain_react` | D | ✅ | 8 | 4 | 35,744 | 10940 | 10900 | 41 |
| 1 | `66f2a414` | Long Structured Data | `langchain_react` | B | ❌ | 5 | 4 | 19,495 | 4940 | 4865 | 75 |
| 1 | `66ee4c55` | Single-Document QA | `langchain_react` | D | ✅ | 18 | 6 | 68,512 | 13683 | 13563 | 120 |
| 1 | `66f4cd2c` | Single-Document QA | `langchain_react` | D | ✅ | 13 | 4 | 14,893 | 8560 | 8500 | 60 |
| 1 | `66f2c44e` | Multi-Document QA | `langchain_react` | C | ✅ | 15 | 6 | 89,446 | 13030 | 12952 | 78 |
| 1 | `66ec3fa7` | Long In-context Lear | `langchain_react` | B | ✅ | 12 | 4 | 9,873 | 8713 | 8633 | 80 |
| 1 | `66fe8eb3` | Single-Document QA | `langchain_react` | D | ❌ | 5 | 4 | 7,319 | 5634 | 5589 | 44 |
| 1 | `6724631e` | Single-Document QA | `langchain_react` | D | ✅ | 14 | 6 | 113,034 | 13811 | 13693 | 118 |
| 1 | `66f2cacb` | Multi-Document QA | `langchain_react` | C | ✅ | 9 | 4 | 49,185 | 7970 | 7885 | 85 |
| 1 | `66ed3148` | Single-Document QA | `langchain_react` | B | ✅ | 11 | 6 | 46,128 | 10570 | 10495 | 75 |
| 1 | `66f016e6` | Multi-Document QA | `langchain_react` | D | ✅ | 16 | 6 | 25,673 | 11688 | 11608 | 80 |
| 1 | `67246903` | Single-Document QA | `langchain_react` | A | ✅ | 8 | 3 | 27,887 | 5537 | 5475 | 62 |
| 1 | `66f618f1` | Single-Document QA | `langchain_react` | D | ❌ | 11 | 4 | 11,502 | 9472 | 9426 | 46 |

## Current pooled LongBench means (three saved runs)

Cross-framework means pool 300 task observations (100 from each saved run). Wall time is total agent task wall time; residual subtracts model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |
