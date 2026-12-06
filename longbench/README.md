# LongBench

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Arithmetic mean across three saved runs, each with 100 task observations per framework (equivalently, pooled mean across 300 observations); no new LongBench run was started.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **38,343.20** | 12,168.47 | 68.16 |
| ISh Blackboard | 39,760.22 | 12,363.62 | 606.16 |
| LangChain ReAct | 54,163.08 | 13,732.80 | 113.11 |
| DeepAgents | 72,329.23 | 16,400.59 | 172.36 |
| Google ADK | 48,716.60 | 13,706.75 | 🟩 **37.93** |

Run-level means by saved run:

| Framework | Run 2 wall (ms) | Run 2 residual (ms) | Rerun wall (ms) | Rerun residual (ms) | Run 3 wall (ms) | Run 3 residual (ms) | Mean wall (ms) | Mean residual (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ISh | 11,142.87 | 71.95 | 12,568.05 | 59.88 | 12,794.48 | 72.64 | 12,168.47 | 68.16 |
| ISh Blackboard | 9,851.47 | 179.28 | 13,469.37 | 192.55 | 13,770.04 | 1,446.66 | 12,363.62 | 606.16 |
| LangChain ReAct | 13,525.72 | 111.96 | 13,767.35 | 115.75 | 13,905.34 | 111.62 | 13,732.80 | 113.11 |
| DeepAgents | 16,218.46 | 171.00 | 16,970.91 | 171.21 | 16,012.39 | 174.88 | 16,400.59 | 172.36 |
| Google ADK | 13,625.13 | 39.87 | 13,174.34 | 36.48 | 14,320.79 | 37.43 | 13,706.75 | 🟩 **37.93** |


### How to interpret these means

The primary table pools 300 task observations from three saved 100-task runs; the following table exposes run-to-run variation. Wall time includes model waits. Residual subtracts model time and includes non-model tool/framework work; it is not pure runtime. Accuracy appears in the individual run scorecards, so lower token use or latency does not imply higher accuracy. Blackboard's pooled residual is sensitive to its high Run 3 value, shown in the run-level table.

<!-- latest-mean-metrics:end -->

Blackboard is designed for shared working data: an application, an agent, and
multiple subagents can publish and retrieve values or documents without copying
all shared state into each prompt. It is not a conversation compactor. This
LongBench adapter runs one agent per task (`context_compaction` is off), so the
saved runs do not exercise large-team collaboration. Across the three saved
runs, ISh averaged 55.0% accuracy and 38,343 tokens; ISh Blackboard averaged
54.7% accuracy and 39,760 tokens (about 3.7% more). These observations show
similar accuracy and higher token use for Blackboard in this workload; they do
not support a LongBench benefit claim for Blackboard.
