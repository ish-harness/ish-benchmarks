# Tool selection results

Model: `<BENCHMARK_MODEL>`

Custom live harness comparison; these are not official BFCL scores.

## tool_selection

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 4544.5/160/4704.5 | 5 | 3145.012 | 4 | 2722.002 | 5 | 423.011 |
| google_adk | 100.0% (4/4) | 757/161.2/918.2 | 3 | 3378.39 | 5 | 2589.43 | 4 | 788.961 |
| ish | 100.0% (4/4) | 659/162/821 | 1 | 2028.4 | 1 | 2019.807 | 1 | 8.594 |
| ish_blackboard | 100.0% (4/4) | 1583.8/160.5/1744.2 | 4 | 2427.813 | 3 | 2410.553 | 3 | 17.26 |
| langchain_react | 100.0% (4/4) | 660.5/163.2/823.8 | 2 | 2317.676 | 2 | 2298.591 | 2 | 19.085 |

Lowest observed means (descriptive): tokens **ish**; wall latency **ish**; model latency **ish**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **ish**; model latency **ish**.

## irrelevant_tool_typed_argument

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 4419.8/62.8/4482.5 | 5 | 2271.727 | 3 | 2224.209 | 3 | 47.517 |
| google_adk | 100.0% (4/4) | 641/62.5/703.5 | 3 | 2396.827 | 5 | 2372.204 | 5 | 24.623 |
| ish | 100.0% (4/4) | 537/68.5/605.5 | 2 | 2204.642 | 2 | 2197.284 | 2 | 7.358 |
| ish_blackboard | 100.0% (4/4) | 1457.5/61/1518.5 | 4 | 2039.236 | 1 | 2030.356 | 1 | 8.879 |
| langchain_react | 100.0% (4/4) | 532.8/63.2/596 | 1 | 2375.857 | 4 | 2358.161 | 4 | 17.696 |

Lowest observed means (descriptive): tokens **langchain_react**; wall latency **ish_blackboard**; model latency **ish_blackboard**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **langchain_react**; wall latency **No clear winner**; model latency **No clear winner**.

## multi_turn_inventory_action

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 17661.5/418.2/18079.8 | 5 | 10693.569 | 5 | 10568.834 | 5 | 124.735 |
| google_adk | 100.0% (4/4) | 4198.8/514.8/4713.5 | 2 | 8817.102 | 3 | 8746.839 | 3 | 70.263 |
| ish | 100.0% (4/4) | 4435.8/479.8/4915.5 | 3 | 9647.579 | 4 | 9620.21 | 4 | 27.369 |
| ish_blackboard | 100.0% (4/4) | 7665.8/444.5/8110.2 | 4 | 8411.135 | 1 | 8379.565 | 1 | 31.569 |
| langchain_react | 100.0% (4/4) | 4170.2/469.5/4639.8 | 1 | 8485.054 | 2 | 8441.574 | 2 | 43.48 |

Lowest observed means (descriptive): tokens **langchain_react**; wall latency **ish_blackboard**; model latency **ish_blackboard**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.
