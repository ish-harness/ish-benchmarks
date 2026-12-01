# Benchmark Results Overview

This page consolidates validated mean token usage, mean wall time, and mean residual from saved benchmark results. 🟩 marks the lowest mean token usage or residual within each workload; wall time is not winner-highlighted. Wall and residual values are in milliseconds. Residual is agent/framework time after subtracting model time. See each suite README for sources and measurement details.

> These are benchmark-specific workloads, not a cross-suite ranking. Framework coverage differs by workload. LongBench pools three saved 100-task runs; no new run was started. The τ² row is one selected task per framework, not a full-suite result. Local Runtime makes no model calls, so token usage is unavailable.

## [Local Runtime](local_runtime/README.md)

**What it measures:** Deterministic offline tool-call replay for native ISh and ISh Blackboard, isolating local orchestration without model or network latency. **How to read it:** Wall time and residual are the same measurement; tokens are unavailable.

No model calls; token usage is unavailable and wall time equals measured replay time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | — | 0.3054 | 🟩 **0.3054** |
| ISh Blackboard | — | 0.4051 | 0.4051 |

## [Coding Agent](coding_agent/README.md)

**What it measures:** A small Python code change followed by the repository’s focused tests. **How to read it:** Each row averages four repetitions. Check correctness in the suite results alongside tokens and latency; lower resource use alone does not mean a task was solved correctly.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,629.8** | 5,498.6 | 47.5 |
| ISh Blackboard | 4,013.2 | 7,558.6 | 🟩 **25.0** |
| LangChain ReAct | 2,161.2 | 7,058.9 | 420.0 |
| DeepAgents | 10,630.2 | 5,997.7 | 107.8 |
| Google ADK | 1,734.0 | 6,232.3 | 218.7 |

## [Large Codebase Agent](large_codebase_agent/README.md)

**What it measures:** Finding and fixing a defect across a multi-file Python codebase, then running its test suite. **How to read it:** Each row averages four repetitions; wall time includes model wait, while residual isolates the non-model portion. Use the suite’s correctness results to interpret cost and speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **9,721.8** | 7,121.2 | 🟩 **91.2** |
| ISh Blackboard | 13,153.5 | 9,024.8 | 93.4 |
| LangChain ReAct | 11,013.5 | 11,090.4 | 586.9 |
| DeepAgents | 25,017.8 | 10,438.5 | 244.3 |
| Google ADK | 10,566.0 | 9,179.1 | 246.2 |

## [Independent Tool Fanout](independent_tool_fanout/README.md)

**What it measures:** Retrieving three independent service signals in one task, including whether the framework overlaps independent tool work. **How to read it:** Four repetitions are averaged. Wall time includes model and tool waits; residual captures the remaining framework/tool orchestration time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 630.2 | 2,832.9 | 🟩 **157.3** |
| ISh Blackboard | 742.0 | 2,992.2 | 481.1 |
| LangChain ReAct | 🟩 **620.0** | 2,686.8 | 165.1 |
| DeepAgents | 4,508.8 | 3,984.7 | 406.1 |
| Google ADK | 687.5 | 3,332.1 | 185.2 |

## [Source Grounded Skills](source_grounded_skills/README.md)

**What it measures:** Finding relevant skill documents, ignoring decoys, and answering from the retrieved source material. **How to read it:** Four repetitions are averaged; token and latency means describe resource use, while answer grounding and correctness are separate outcomes in the suite results.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **4,124.8** | 6,627.9 | 35.7 |
| ISh Blackboard | 4,239.2 | 5,525.2 | 🟩 **9.7** |
| LangChain ReAct | 5,843.5 | 7,585.8 | 189.2 |
| DeepAgents | 11,034.2 | 7,733.7 | 133.5 |
| Google ADK | 7,355.2 | 7,061.9 | 187.2 |

## [Tool Selection](tool_selection/README.md)

**What it measures:** Three separate tasks: selecting tools for a request, handling typed arguments among irrelevant tools, and completing a stateful inventory action that requires confirmation. **How to read it:** Interpret each workload separately; the stateful task’s grader checks action order and final state. Four repetitions are averaged per framework and workload.

### Tool Selection

Compares choosing the relevant tools for a request with distractor tools available.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **807.8** | 2,328.2 | 🟩 **3.6** |
| ISh Blackboard | 938.0 | 2,893.8 | 14.5 |
| LangChain ReAct | 818.2 | 2,438.0 | 10.4 |
| DeepAgents | 4,706.8 | 4,071.3 | 141.9 |
| Google ADK | 917.8 | 2,967.0 | 261.1 |

### Irrelevant Typed Argument

Tests whether the agent supplies correct typed arguments while ignoring irrelevant tool choices.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 599.5 | 2,118.5 | 🟩 **3.5** |
| ISh Blackboard | 725.0 | 3,247.6 | 4.7 |
| LangChain ReAct | 🟩 **598.2** | 2,689.7 | 13.5 |
| DeepAgents | 4,481.0 | 4,494.2 | 41.1 |
| Google ADK | 701.8 | 2,430.3 | 12.5 |

### Multi-turn Inventory Action

Tests a reservation flow where the agent must wait for confirmation before changing state, then retrieve the updated status.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 4,613.2 | 8,900.2 | 🟩 **16.8** |
| ISh Blackboard | 5,063.8 | 10,926.9 | 17.8 |
| LangChain ReAct | 🟩 **4,585.0** | 9,189.5 | 62.3 |
| DeepAgents | 18,128.2 | 9,689.1 | 105.9 |
| Google ADK | 4,712.8 | 9,642.3 | 55.0 |

## [Workflow Engines](workflow_engines/README.md)

**What it measures:** Framework-native orchestration of the same staged workflow and task fixtures. **How to read it:** Four runs are averaged. Wall time includes model calls; residual is the measured non-model orchestration portion. These results describe this workflow, not general framework speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,111.2** | 6,390.6 | 11.8 |
| ISh Blackboard | 1,699.8 | 7,066.7 | 🟩 **10.6** |
| LangGraph | 1,380.8 | 6,341.6 | 12.6 |
| Google ADK | 1,144.5 | 7,453.7 | 18.8 |

## [LongBench](longbench/README.md)

**What it measures:** Long-context question answering over the selected LongBench task sample. **How to read it:** The table averages 300 task observations across three saved 100-task runs. Wall time includes model latency; residual is the non-model portion. The per-run table shows variability, including the high ISh Blackboard residual in Run 3. Accuracy is reported in the individual run scorecards, so token or time means do not establish which framework answered more accurately.

Arithmetic mean across three saved runs (100 tasks each); the suite README includes per-run metrics.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |

## [τ² Official Sample](tau2_official/README.md)

**What it measures:** One frozen English retail task using the official τ² simulator and evaluator, with all participants routed to the selected model `<BENCHMARK_MODEL>`. **How to read it:** Each value is a single-task observation, not a full-suite average or leaderboard result. Use official reward and action correctness alongside tokens and latency; this sample is too small for broad performance conclusions.

Single-task sample; wall time sums agent-turn durations and residual subtracts summed agent model time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 50,285 | 16,123.0 | 73.7 |
| ISh Blackboard | 53,669 | 19,812.4 | 🟩 **26.4** |
| LangChain | 69,678 | 16,831.7 | 622.3 |
| DeepAgents | 88,180 | 15,388.0 | 167.1 |
| Google ADK | 🟩 **40,164** | 15,505.2 | 540.3 |

## Metric definitions

- **Mean token usage:** arithmetic mean of per-repetition or per-task total tokens from the saved result files.
- **Mean wall time:** arithmetic mean of total agent-run wall time; for τ², the sum of agent-turn wall durations.
- **Mean residual:** arithmetic mean of wall time minus model time; for τ², the agent-turn wall sum minus summed agent model-call latency.
- Local Runtime uses a mock model, so its measured wall time is also its residual and it has no token count.
