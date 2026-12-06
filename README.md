# ISH Benchmarks — Agent Runtime Evaluation

This repository contains reproducible benchmark suites, methodology, and saved results for **ISH (Isolated State Harness)** and selected agent runtimes. ISH is a Rust-powered runtime for tool-using agents and durable workflows; the [runtime source and six SDKs](https://github.com/ish-harness/ish-harness) are maintained separately.

See the [official ISH documentation](https://ish-harness.github.io/) for runtime concepts, the [six-language example repository](https://github.com/ish-harness/ish-examples) for runnable integrations, and [ISH Code](https://github.com/ish-harness/ish-code) for the Rust coding-agent CLI.

## Benchmark Results Overview

This page consolidates validated mean token usage, mean wall time, and mean residual from saved benchmark results. 🟩 marks the lowest mean token usage or residual within each workload; wall time is not winner-highlighted. Wall and residual values are in milliseconds. Residual is agent/framework time after subtracting model time. See each suite README for sources and measurement details.

> These are benchmark-specific workloads, not a cross-suite ranking. Framework coverage differs by workload. LongBench pools three saved 100-task runs; no new run was started. The τ² row is one selected task per framework, not a full-suite result. Local Runtime makes no model calls, so token usage is unavailable.

## [Local Runtime](local_runtime/README.md)

**What it measures:** Deterministic offline tool-call replay for native ISh and ISh Blackboard, isolating local orchestration without model or network latency. **How to read it:** Wall time and residual are the same measurement; tokens are unavailable.

No model calls; token usage is unavailable and wall time equals measured replay time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | — | 0.3185 | 🟩 **0.3185** |
| ISh Blackboard | — | 0.4214 | 0.4214 |

## [Coding Agent](coding_agent/README.md)

**What it measures:** A small Python code change followed by the repository’s focused tests. **How to read it:** Each row averages four repetitions. Check correctness in the suite results alongside tokens and latency; lower resource use alone does not mean a task was solved correctly.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 1,812.2 | 6,901.4 | 107.5 |
| ISh Blackboard | 4,284.0 | 8,913.0 | 🟩 **35.7** |
| LangChain ReAct | 2,134.0 | 8,447.4 | 343.0 |
| DeepAgents | 9,292.0 | 6,247.2 | 106.4 |
| Google ADK | 🟩 **1,530.8** | 7,903.4 | 139.7 |

## [Large Codebase Agent](large_codebase_agent/README.md)

**What it measures:** Finding and fixing a defect across a multi-file Python codebase, then running its test suite. **How to read it:** Each row averages four repetitions; wall time includes model wait, while residual isolates the non-model portion. Use the suite’s correctness results to interpret cost and speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **9,235.0** | 8,034.6 | 98.4 |
| ISh Blackboard | 13,085.8 | 7,991.1 | 108.1 |
| LangChain ReAct | 10,338.2 | 8,151.9 | 261.2 |
| DeepAgents | 25,466.2 | 9,943.2 | 181.3 |
| Google ADK | 10,107.2 | 8,028.6 | 🟩 **95.7** |

## [Independent Tool Fanout](independent_tool_fanout/README.md)

**What it measures:** Retrieving three independent service signals in one task, including whether the framework overlaps independent tool work. **How to read it:** Four repetitions are averaged. Wall time includes model and tool waits; residual captures the remaining framework/tool orchestration time.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 628.0 | 3,265.3 | 163.2 |
| ISh Blackboard | 1,480.0 | 3,243.3 | 540.0 |
| LangChain ReAct | 🟩 **623.2** | 2,874.1 | 178.8 |
| DeepAgents | 4,510.2 | 2,945.5 | 329.7 |
| Google ADK | 692.5 | 3,039.3 | 🟩 **140.9** |

## [Source Grounded Skills](source_grounded_skills/README.md)

**What it measures:** Finding relevant skill documents, ignoring decoys, and answering from the retrieved source material. **How to read it:** Four repetitions are averaged; token and latency means describe resource use, while answer grounding and correctness are separate outcomes in the suite results.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **4,171.5** | 5,715.3 | 79.5 |
| ISh Blackboard | 4,984.5 | 5,733.8 | 🟩 **17.8** |
| LangChain ReAct | 5,812.2 | 8,376.2 | 156.8 |
| DeepAgents | 11,052.2 | 7,236.7 | 133.4 |
| Google ADK | 7,334.8 | 7,839.2 | 148.0 |

## [Tool Selection](tool_selection/README.md)

**What it measures:** Three separate tasks: selecting tools for a request, handling typed arguments among irrelevant tools, and completing a stateful inventory action that requires confirmation. **How to read it:** Interpret each workload separately; the stateful task’s grader checks action order and final state. Four repetitions are averaged per framework and workload.

### Tool Selection

Compares choosing the relevant tools for a request with distractor tools available.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **813.5** | 3,867.7 | 🟩 **5.2** |
| ISh Blackboard | 1,667.5 | 3,131.5 | 82.7 |
| LangChain ReAct | 820.5 | 2,955.8 | 19.8 |
| DeepAgents | 4,705.5 | 3,649.4 | 151.0 |
| Google ADK | 916.5 | 3,025.5 | 313.4 |

### Irrelevant Typed Argument

Tests whether the agent supplies correct typed arguments while ignoring irrelevant tool choices.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **597.5** | 2,491.2 | 🟩 **5.3** |
| ISh Blackboard | 1,451.8 | 2,249.7 | 5.8 |
| LangChain ReAct | 603.5 | 2,059.8 | 20.3 |
| DeepAgents | 4,480.5 | 2,622.5 | 42.1 |
| Google ADK | 705.5 | 3,028.3 | 15.1 |

### Multi-turn Inventory Action

Tests a reservation flow where the agent must wait for confirmation before changing state, then retrieve the updated status.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **4,605.2** | 11,365.5 | 🟩 **12.4** |
| ISh Blackboard | 7,650.0 | 9,148.1 | 13.2 |
| LangChain ReAct | 4,614.5 | 11,294.6 | 51.1 |
| DeepAgents | 18,061.5 | 9,651.3 | 95.5 |
| Google ADK | 4,678.5 | 10,314.5 | 46.0 |

## [Workflow Engines](workflow_engines/README.md)

**What it measures:** Framework-native orchestration of the same staged workflow and task fixtures. **How to read it:** Four runs are averaged. Wall time includes model calls; residual is the measured non-model orchestration portion. These results describe this workflow, not general framework speed.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **1,109.5** | 7,443.7 | 🟩 **8.0** |
| ISh Blackboard | 3,899.0 | 8,083.2 | 9.0 |
| Google ADK | 1,144.0 | 6,357.9 | 26.4 |
| LangGraph | 1,367.5 | 7,268.5 | 18.4 |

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
