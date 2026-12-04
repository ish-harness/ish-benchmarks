# Local runtime benchmark

> This detailed report summarizes the saved result artifacts in this directory. The suite README repeats selected means rounded to one decimal; it is not a separate run. See the [suite summary](../README.md).
Runs: 200; warmups: 20
Paired order randomized with seed: 20261107

| Implementation | Correct | Mean ms | p90 ms | 95% CI |
|---|---:|---:|---:|---:|
| ish | 200/200 | 0.3185 | 0.3458 | 0.3088–0.3332 |
| ish_blackboard | 200/200 | 0.4214 | 0.4800 | 0.4087–0.4386 |

Mean-latency winner: **ish**; lowest observed mean: ish.

This deterministic local replay isolates harness overhead and uses no network or live model.
