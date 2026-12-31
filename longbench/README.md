# LongBench

<!-- latest-mean-metrics:start -->
## ISh 0.2.1: one pass (2026-12-31)

One pass of 100 tasks per framework
(`results/parity_021_20261231_traced_100/`). No winner is marked: a single pass
does not support one. Two `ish_blackboard` tasks that first failed on a provider
rate limit were rerun, and the rerun rows are the ones counted.

| Framework | Correct (of 100) | Tasks ending in an error | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|---:|---:|
| ISh | 60 | 0 | 51,112.55 | 12,125.73 | 36.52 |
| ISh Blackboard | 57 | 0 | 52,719.33 | 10,259.97 | 107.09 |
| LangChain ReAct | 56 | 1 | 51,196.62 | 11,169.48 | 85.15 |
| DeepAgents | 52 | 3 | 68,487.62 | 15,110.59 | 145.58 |
| Google ADK | 56 | 2 | 49,806.85 | 12,327.70 | 35.68 |

## Older results (0.1.0 era)

These three saved runs used the pre-release ISh 0.1.0 and are not comparable with
the pass above. Arithmetic mean across 300 observations per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 38,343.20 | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 37.93 |

Run-level means by saved run:

| Framework | Run 2 wall (ms) | Run 2 residual (ms) | Rerun wall (ms) | Rerun residual (ms) | Run 3 wall (ms) | Run 3 residual (ms) | Mean wall (ms) | Mean residual (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ISh | 11,142.87 | 71.95 | 12,568.05 | 59.88 | 12,794.48 | 72.64 | 12,168.47 | 68.16 |
| ISh Blackboard | 9,851.47 | 179.28 | 13,469.37 | 192.55 | 13,770.04 | 1,446.66 | 12,363.62 | 606.16 |
| LangChain ReAct | 13,525.72 | 111.96 | 13,767.35 | 115.75 | 13,905.34 | 111.62 | 13,732.80 | 113.11 |
| DeepAgents | 16,218.46 | 171.00 | 16,970.91 | 171.21 | 16,012.39 | 174.88 | 16,400.59 | 172.36 |
| Google ADK | 13,625.13 | 39.87 | 13,174.34 | 36.48 | 14,320.79 | 37.43 | 13,706.75 | 37.93 |

### How to interpret these means

Wall time includes model waits. Residual subtracts model time and includes non-model tool/framework work; it is not pure runtime. Lower token use or latency does not imply higher accuracy. The older Blackboard pooled residual is sensitive to its high Run 3 value, shown in the run-level table.

<!-- latest-mean-metrics:end -->

Blackboard is designed for shared working data: an application, an agent, and
multiple subagents can publish and retrieve values or documents without copying
all shared state into each prompt. It is not a conversation compactor. This
LongBench adapter runs one agent per task (`context_compaction` is off), so the
saved runs do not exercise large-team collaboration. Across the three older
0.1.0-era runs, ISh averaged 55.0% accuracy and 38,343 tokens; ISh Blackboard averaged
54.7% accuracy and 39,760 tokens (about 3.7% more). These observations show
similar accuracy and higher token use for Blackboard in this workload; they do
not support a LongBench benefit claim for Blackboard.
