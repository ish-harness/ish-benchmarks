# Tool selection results

Model: `claude-haiku-5-5`

Custom live harness comparison; these are not official BFCL scores.

## tool_selection

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 9468/343.8/9811.8 | 5 | 2527.72 | 4 | 2258.795 | 5 | 268.925 |
| google_adk | 100.0% (4/4) | 2436/339.5/2775.5 | 3 | 2806.535 | 5 | 2210.945 | 4 | 595.59 |
| ish | 100.0% (4/4) | 2144/343.8/2487.8 | 2 | 1751.595 | 3 | 1737.623 | 3 | 13.972 |
| ish_blackboard | 100.0% (4/4) | 4302/350.2/4652.2 | 4 | 1747.58 | 2 | 1736.804 | 2 | 10.775 |
| langchain_react | 100.0% (4/4) | 2144/339/2483 | 1 | 1716.452 | 1 | 1701.086 | 1 | 15.366 |

Lowest observed means (descriptive): tokens **langchain_react**; wall latency **langchain_react**; model latency **langchain_react**; harness residual **ish_blackboard**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.

## irrelevant_tool_typed_argument

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 9198/165/9363 | 4 | 1807.423 | 5 | 1776.033 | 5 | 31.39 |
| google_adk | 100.0% (4/4) | 2182/165/2347 | 2 | 1690.26 | 4 | 1683.711 | 4 | 6.549 |
| ish | 100.0% (4/4) | 1874/165/2039 | 1 | 1174.485 | 1 | 1171.624 | 1 | 2.861 |
| ish_blackboard | 100.0% (4/4) | 4032/165/4197 | 3 | 1208.654 | 2 | 1200.875 | 2 | 7.779 |
| langchain_react | 100.0% (4/4) | 1874/165/2039 | 1 | 1685.846 | 3 | 1677.283 | 3 | 8.563 |

Lowest observed means (descriptive): tokens **ish, langchain_react**; wall latency **ish**; model latency **ish**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.

## multi_turn_inventory_action

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 37459.5/1424.5/38884 | 5 | 9004.103 | 4 | 8952.749 | 4 | 51.353 |
| google_adk | 100.0% (4/4) | 12906/1021.2/13927.2 | 3 | 9125.93 | 5 | 9108.743 | 5 | 17.187 |
| ish | 100.0% (4/4) | 11867/1342/13209 | 2 | 7684.757 | 2 | 7675.972 | 2 | 8.784 |
| ish_blackboard | 100.0% (4/4) | 19064.5/1321.8/20386.2 | 4 | 7430.316 | 1 | 7417.599 | 1 | 12.717 |
| langchain_react | 100.0% (4/4) | 11747.5/1335.8/13083.2 | 1 | 7778.847 | 3 | 7757.496 | 3 | 21.352 |

Lowest observed means (descriptive): tokens **langchain_react**; wall latency **ish_blackboard**; model latency **ish_blackboard**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.
