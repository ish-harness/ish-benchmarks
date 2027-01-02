# LongBench-v2 Tool-Use Harness Comparison

- **Benchmark**: first 100 canonical tasks from THUDM/LongBench-v2 (503 total; this is a custom tool-mediated subset, not the official direct-answer leaderboard protocol)
- **Model**: `claude-haiku-5-5` | **Temperature**: omitted (unsupported by Azure GPT-5.6); **reasoning effort**: `medium`
- **Sampling and request parity**: Azure Responses API on every adapter, `reasoning_effort=medium`, `store=false` with no response-ID continuation or remote tools, temperature omitted because Azure GPT-5 reasoning models do not support it, 180-second timeout, up to three SDK-level retries for transient request failures (including 429), no sampling seed or explicit output-token cap, and a shared 20-logical-model-call limit per task. Retry/backoff time is included in model latency; token counts reflect provider-reported usage from successful responses. Each adapter uses its framework's supported native agent and tool integration; framework defaults and capabilities remain enabled and are part of the comparison.
- **Scoring and leakage controls**: answer extraction follows the official LongBench-v2 answer phrase; gold labels are passed only to the scorer, never to an adapter. `ish` and `ish_blackboard` are separate ISh configurations in the five-arm comparison.
- Each framework runs through its native agent/runtime API and retains its documented default harness behavior and tools. All arms receive the same task and benchmark-specific search/read functions; DeepAgents' native tools remain available in addition to them, and framework-specific capabilities are part of the measured configuration.
- **Live Runs**: 500 across 1 round(s)
- **Failed runs**: 3; failed runs are scored incorrect and must be distinguished from completed answers.
- Model latency is summed provider-call duration. The residual (wall minus model time) includes framework and tool work; it is not pure runtime overhead.
- The selected first 100 items are canonical dataset rows (18 easy, 32 hard, 50 unknown; 14 long, 20 medium, 16 short, 50 unknown). Results describe this subset only.

## Summary Scorecard

| Framework | Accuracy | Tool Use Rate | Mean Tool Calls | Mean Tokens | Mean Wall Time | Mean Model Time | Mean Agent + Tool Residual | Mean Model Calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`ish`** | **59.0%** (59/100) | 100.0% | 8.2 | 41,706 | 10894.4 ms | 10873.2 ms | 21.1 ms | 4.6 |
| **`ish_blackboard`** | **56.0%** (56/100) | 100.0% | 8.6 | 60,035 | 12330.0 ms | 12270.1 ms | 59.9 ms | 5.2 |
| **`deepagents`** | **58.0%** (58/100) | 100.0% | 9.1 | 70,760 | 11760.9 ms | 11667.0 ms | 93.9 ms | 5.0 |
| **`google_adk`** | **56.0%** (56/100) | 100.0% | 9.3 | 48,258 | 10409.5 ms | 10380.9 ms | 28.6 ms | 5.1 |
| **`langchain_react`** | **60.0%** (60/100) | 100.0% | 8.7 | 47,612 | 9916.7 ms | 9859.3 ms | 57.4 ms | 4.9 |

## Metric Leaders

No composite winner is declared; correctness, token use, and latency are separate outcomes.

- **Accuracy**: `langchain_react` (60.0%)
- **Mean tokens**: `ish` (41,706)
- **Mean wall time**: `langchain_react` (9916.7 ms)
- **Mean model time**: `langchain_react` (9859.3 ms)
- **Mean agent + tool residual**: `ish` (21.1 ms)
- **Tool use rate**: `ish`, `ish_blackboard`, `deepagents`, `google_adk`, `langchain_react` (100.0%)

## Task-Level Detail (Recent Sample)

| Round | Task ID | Domain | Framework | Target | Correct | Tool Calls | Model Calls | Tokens | Wall ms | Model ms | Agent + Tool ms |
|---:|---|---|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | `66f2cacb` | Multi-Document QA | `deepagents` | C | ✅ | 5 | 3 | 40,989 | 7968 | 7932 | 36 |
| 1 | `66f2cacb` | Multi-Document QA | `ish_blackboard` | C | ✅ | 8 | 4 | 66,564 | 9249 | 9190 | 59 |
| 1 | `66f2cacb` | Multi-Document QA | `ish` | C | ✅ | 6 | 3 | 35,805 | 6365 | 6357 | 8 |
| 1 | `66f2cacb` | Multi-Document QA | `langchain_react` | C | ✅ | 8 | 4 | 65,678 | 8159 | 8144 | 15 |
| 1 | `66f2cacb` | Multi-Document QA | `google_adk` | C | ✅ | 6 | 3 | 35,466 | 6526 | 6515 | 11 |
| 1 | `66ed3148` | Single-Document QA | `google_adk` | B | ✅ | 5 | 4 | 16,445 | 6474 | 6468 | 6 |
| 1 | `66ed3148` | Single-Document QA | `ish_blackboard` | B | ✅ | 6 | 4 | 22,097 | 10085 | 10060 | 25 |
| 1 | `66ed3148` | Single-Document QA | `deepagents` | B | ✅ | 4 | 3 | 21,307 | 6111 | 6080 | 31 |
| 1 | `66ed3148` | Single-Document QA | `langchain_react` | B | ✅ | 7 | 6 | 35,285 | 11015 | 10999 | 15 |
| 1 | `66ed3148` | Single-Document QA | `ish` | B | ✅ | 8 | 6 | 35,861 | 13267 | 13260 | 7 |
| 1 | `66f016e6` | Multi-Document QA | `ish_blackboard` | D | ✅ | 5 | 3 | 14,292 | 12754 | 12723 | 31 |
| 1 | `66f016e6` | Multi-Document QA | `deepagents` | D | ✅ | 5 | 3 | 21,808 | 13945 | 13910 | 35 |
| 1 | `66f016e6` | Multi-Document QA | `google_adk` | D | ✅ | 6 | 3 | 10,100 | 10451 | 10441 | 10 |
| 1 | `66f016e6` | Multi-Document QA | `ish` | D | ✅ | 5 | 3 | 10,358 | 12320 | 12312 | 8 |
| 1 | `66f016e6` | Multi-Document QA | `langchain_react` | D | ✅ | 6 | 3 | 9,902 | 8748 | 8728 | 19 |
| 1 | `67246903` | Single-Document QA | `ish` | A | ✅ | 5 | 3 | 33,332 | 5971 | 5963 | 8 |
| 1 | `67246903` | Single-Document QA | `langchain_react` | A | ✅ | 5 | 3 | 33,245 | 5256 | 5238 | 18 |
| 1 | `67246903` | Single-Document QA | `ish_blackboard` | A | ✅ | 5 | 3 | 36,264 | 7436 | 7404 | 32 |
| 1 | `67246903` | Single-Document QA | `google_adk` | A | ✅ | 5 | 3 | 33,457 | 6294 | 6287 | 7 |
| 1 | `67246903` | Single-Document QA | `deepagents` | A | ✅ | 5 | 3 | 44,255 | 6550 | 6520 | 30 |
| 1 | `66f618f1` | Single-Document QA | `google_adk` | D | ✅ | 14 | 7 | 37,772 | 13205 | 13195 | 9 |
| 1 | `66f618f1` | Single-Document QA | `ish_blackboard` | D | ❌ | 12 | 5 | 24,418 | 7613 | 7597 | 15 |
| 1 | `66f618f1` | Single-Document QA | `langchain_react` | D | ❌ | 7 | 4 | 15,693 | 5518 | 5498 | 20 |
| 1 | `66f618f1` | Single-Document QA | `deepagents` | D | ❌ | 14 | 7 | 58,487 | 9457 | 9405 | 52 |
| 1 | `66f618f1` | Single-Document QA | `ish` | D | ❌ | 10 | 5 | 22,487 | 7730 | 7703 | 26 |
