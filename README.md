# ISH Benchmarks — Agent Runtime Evaluation

This repository contains reproducible benchmark suites, methodology, and saved results for **ISH (Isolated State Harness)** and selected agent runtimes. ISH is a Rust-powered runtime for tool-using agents and durable workflows; the [runtime source and six SDKs](https://github.com/ish-harness/ish-harness) are maintained separately.

See the [official ISH documentation](https://ish-harness.github.io/) for runtime concepts, the [six-language example repository](https://github.com/ish-harness/ish-examples) for runnable integrations, and [ISH Code](https://github.com/ish-harness/ish-code) for the Rust coding-agent CLI.

## Benchmark Results Overview

Results for **gpt-5.6-luna (ISH 0.2.1)** and **Claude Haiku 5.5 (ISH 0.2.3)** are side by side in [Results by model](RESULTS_BY_MODEL.md). The tables on this page are the gpt-5.6-luna, ISH 0.2.1 results.

This page consolidates validated mean token usage, mean wall time, and mean residual from saved benchmark results. 🟩 marks a supported winner only (tokens or residual): all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner. Wall and residual values are in milliseconds. Residual is agent/framework time after subtracting model time. See each suite README for sources and measurement details.

> These are benchmark-specific workloads, not a cross-suite ranking. Framework coverage differs by workload. LongBench has one 100-task pass on ISh 0.2.1, shown without a winner; the older three-run pooled means are from the 0.1.0 era. The τ² row is one selected task per framework, not a full-suite result. Local Runtime makes no model calls, so token usage is unavailable.

## [Local Runtime](local_runtime/README.md)

**What it measures:** Deterministic offline tool-call replay for native ISh and ISh Blackboard, isolating local orchestration without model or network latency. **How to read it:** Wall time and residual are the same measurement; tokens are unavailable.

No model calls; token usage is unavailable and wall time equals measured replay time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | — | 2.5080 | 🟩 **2.5080** |
| ISh Blackboard | — | 4.2790 | 4.2790 |

## [Coding Agent](coding_agent/README.md)

**What it measures:** A small Python code change followed by the repository’s focused tests. **How to read it:** Each row averages four repetitions. Check correctness in the suite results alongside tokens and latency; lower resource use alone does not mean a task was solved correctly.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 1,957.8 | 5,602.2 | 47.6 |
| ISh Blackboard | 4,136.2 | 5,117.1 | 42.3 |
| LangChain ReAct | 2,168.0 | 8,061.4 | 831.0 |
| DeepAgents | 10,034.2 | 6,383.9 | 141.1 |
| Google ADK | 1,916.8 | 7,743.1 | 573.2 |

## [Large Codebase Agent](large_codebase_agent/README.md)

**What it measures:** Finding and fixing a defect across a multi-file Python codebase, then running its test suite. **How to read it:** Each row averages four repetitions; wall time includes model wait, while residual isolates the non-model portion. Use the suite’s correctness results to interpret cost and speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 10,179.5 | 6,595.7 | 111.4 |
| ISh Blackboard | 14,568.0 | 9,020.5 | 111.6 |
| LangChain ReAct | 11,905.8 | 8,703.8 | 898.5 |
| DeepAgents | 26,184.8 | 10,821.9 | 220.6 |
| Google ADK | 10,971.0 | 7,735.4 | 593.0 |

## [Independent Tool Fanout](independent_tool_fanout/README.md)

**What it measures:** Retrieving three independent service signals in one task, including whether the framework overlaps independent tool work. **How to read it:** Four repetitions are averaged. Wall time includes model and tool waits; residual captures the remaining framework/tool orchestration time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 620.8 | 3,080.5 | 167.5 |
| ISh Blackboard | 1,553.5 | 2,671.8 | 173.7 |
| LangChain ReAct | 623.8 | 2,914.2 | 176.4 |
| DeepAgents | 4,506.5 | 3,382.1 | 574.5 |
| Google ADK | 687.5 | 3,217.7 | 500.9 |

## [Source Grounded Skills](source_grounded_skills/README.md)

**What it measures:** Finding relevant skill documents, ignoring decoys, and answering from the retrieved source material. **How to read it:** Four repetitions are averaged; token and latency means describe resource use, while answer grounding and correctness are separate outcomes in the suite results.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **4,128.8** | 5,446.8 | 23.2 |
| ISh Blackboard | 4,977.0 | 5,460.5 | 17.3 |
| LangChain ReAct | 5,762.8 | 7,715.4 | 333.9 |
| DeepAgents | 11,007.5 | 6,675.8 | 164.7 |
| Google ADK | 7,362.0 | 7,612.1 | 531.2 |

## [Tool Selection](tool_selection/README.md)

**What it measures:** Three separate tasks: selecting tools for a request, handling typed arguments among irrelevant tools, and completing a stateful inventory action that requires confirmation. **How to read it:** Interpret each workload separately; the stateful task’s grader checks action order and final state. Four repetitions are averaged per framework and workload.

### Tool Selection

Compares choosing the relevant tools for a request with distractor tools available.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 821.0 | 2,028.4 | 🟩 **8.6** |
| ISh Blackboard | 1,744.2 | 2,427.8 | 17.3 |
| LangChain ReAct | 823.8 | 2,317.7 | 19.1 |
| DeepAgents | 4,704.5 | 3,145.0 | 423.0 |
| Google ADK | 918.2 | 3,378.4 | 789.0 |

### Irrelevant Typed Argument

Tests whether the agent supplies correct typed arguments while ignoring irrelevant tool choices.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 605.5 | 2,204.6 | 7.4 |
| ISh Blackboard | 1,518.5 | 2,039.2 | 8.9 |
| LangChain ReAct | 🟩 **596.0** | 2,375.9 | 17.7 |
| DeepAgents | 4,482.5 | 2,271.7 | 47.5 |
| Google ADK | 703.5 | 2,396.8 | 24.6 |

### Multi-turn Inventory Action

Tests a reservation flow where the agent must wait for confirmation before changing state, then retrieve the updated status.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 4,915.5 | 9,647.6 | 27.4 |
| ISh Blackboard | 8,110.2 | 8,411.1 | 31.6 |
| LangChain ReAct | 4,639.8 | 8,485.1 | 43.5 |
| DeepAgents | 18,079.8 | 10,693.6 | 124.7 |
| Google ADK | 4,713.5 | 8,817.1 | 70.3 |

## [Workflow Engines](workflow_engines/README.md)

**What it measures:** Framework-native orchestration of the same staged workflow and task fixtures. **How to read it:** Four runs are averaged. Wall time includes model calls; residual is the measured non-model orchestration portion. These results describe this workflow, not general framework speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,128.8** | 6,151.1 | 25.6 |
| ISh Blackboard | 4,132.8 | 6,968.2 | 23.9 |
| Google ADK | 1,145.2 | 6,473.4 | 83.0 |
| LangGraph | 1,383.2 | 7,585.2 | 17.6 |

## [LongBench](longbench/README.md)

**What it measures:** Long-context question answering over the selected LongBench task sample. **How to read it:** Wall time includes model latency; residual is the non-model portion. One pass cannot support a winner on accuracy, tokens or latency.

ISh 0.2.1: one pass of 100 tasks per framework.

| Framework | Correct (of 100) | Tasks ending in an error | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|---:|---:|
| ISh | 60 | 0 | 51,112.55 | 12,125.73 | 36.52 |
| ISh Blackboard | 57 | 0 | 52,719.33 | 10,259.97 | 107.09 |
| LangChain ReAct | 56 | 1 | 51,196.62 | 11,169.48 | 85.15 |
| DeepAgents | 52 | 3 | 68,487.62 | 15,110.59 | 145.58 |
| Google ADK | 56 | 2 | 49,806.85 | 12,327.70 | 35.68 |

Older, 0.1.0-era results (not comparable with the pass above): pooled mean across three saved 100-task runs; the suite README includes per-run metrics.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 38,343.20 | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 37.93 |

## [τ² Official Sample](tau2_official/README.md)

**What it measures:** One frozen English retail task using the official τ² simulator and evaluator, with all participants routed to the selected model `<BENCHMARK_MODEL>`. **How to read it:** Each value is a single-task observation, not a full-suite average or leaderboard result. Use official reward and action correctness alongside tokens and latency; this sample is too small for broad performance conclusions.

Single-task sample; wall time sums agent-turn durations and residual subtracts summed agent model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 51,377 | 14,425.7 | 215.6 |
| ISh Blackboard | 55,750 | 13,790.0 | 66.2 |
| LangChain | 58,187 | 16,436.2 | 1,285.5 |
| DeepAgents | 94,733 | 18,954.4 | 345.3 |
| Google ADK | 40,020 | 16,869.6 | 1,267.5 |

## Metric definitions

The summary tables here and in the suite READMEs are generated from the committed result files by `python3 update_readme_tables.py`.

- **Mean token usage:** arithmetic mean of per-repetition or per-task total tokens from the saved result files.
- **Mean wall time:** arithmetic mean of total agent-run wall time; for τ², the sum of agent-turn wall durations.
- **Mean residual:** arithmetic mean of wall time minus model time; for τ², the agent-turn wall sum minus summed agent model-call latency.
- Local Runtime uses a mock model, so its measured wall time is also its residual and it has no token count.
