# Tool selection results

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).

Model: `<BENCHMARK_MODEL>`

Custom live harness comparison; these are not official BFCL scores.

## tool_selection

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 4544.8/160.8/4705.5 | 5 | 3649.37 | 4 | 3498.343 | 4 | 151.027 |
| google_adk | 100.0% (4/4) | 757/159.5/916.5 | 3 | 3025.521 | 2 | 2712.11 | 1 | 313.41 |
| ish | 100.0% (4/4) | 650/163.5/813.5 | 1 | 3867.723 | 5 | 3862.499 | 5 | 5.223 |
| ish_blackboard | 100.0% (4/4) | 1506/161.5/1667.5 | 4 | 3131.463 | 3 | 3048.729 | 3 | 82.734 |
| langchain_react | 100.0% (4/4) | 658.8/161.8/820.5 | 2 | 2955.849 | 1 | 2936.09 | 2 | 19.758 |

Lowest observed means (descriptive): tokens **ish**; wall latency **langchain_react**; model latency **google_adk**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.

## irrelevant_tool_typed_argument

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 4418.8/61.8/4480.5 | 5 | 2622.544 | 4 | 2580.475 | 4 | 42.069 |
| google_adk | 100.0% (4/4) | 641/64.5/705.5 | 3 | 3028.337 | 5 | 3013.274 | 5 | 15.063 |
| ish | 100.0% (4/4) | 530/67.5/597.5 | 1 | 2491.205 | 3 | 2485.944 | 3 | 5.261 |
| ish_blackboard | 100.0% (4/4) | 1386/65.8/1451.8 | 4 | 2249.698 | 2 | 2243.878 | 2 | 5.82 |
| langchain_react | 100.0% (4/4) | 535.8/67.8/603.5 | 2 | 2059.793 | 1 | 2039.525 | 1 | 20.269 |

Lowest observed means (descriptive): tokens **ish**; wall latency **langchain_react**; model latency **langchain_react**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.

## multi_turn_inventory_action

| Framework | Correct | Mean input/output/total tokens | Token rank | Mean wall ms | Wall rank | Mean model ms | Model rank | Mean framework overhead ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| deepagents | 100.0% (4/4) | 17662.8/398.8/18061.5 | 5 | 9651.288 | 2 | 9555.804 | 2 | 95.484 |
| google_adk | 100.0% (4/4) | 4200.5/478/4678.5 | 3 | 10314.51 | 3 | 10268.523 | 3 | 45.987 |
| ish | 100.0% (4/4) | 4146.5/458.8/4605.2 | 1 | 11365.52 | 5 | 11353.145 | 5 | 12.374 |
| ish_blackboard | 100.0% (4/4) | 7203/447/7650 | 4 | 9148.055 | 1 | 9134.88 | 1 | 13.175 |
| langchain_react | 100.0% (4/4) | 4149.2/465.2/4614.5 | 2 | 11294.64 | 4 | 11243.551 | 4 | 51.089 |

Lowest observed means (descriptive): tokens **ish**; wall latency **ish_blackboard**; model latency **ish_blackboard**; harness residual **ish**.
Statistical winners (all runs must pass; at least 4 repetitions and non-overlapping bootstrap mean intervals): tokens **No clear winner**; wall latency **No clear winner**; model latency **No clear winner**.
