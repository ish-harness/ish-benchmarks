# Local runtime benchmark

Runs: 200; warmups: 20
Paired order randomized with seed: 20261107

| Implementation | Correct | Mean ms | p90 ms | 95% CI |
|---|---:|---:|---:|---:|
| ish | 200/200 | 1.9081 | 2.2077 | 1.8725–1.9458 |
| ish_blackboard | 200/200 | 3.3376 | 3.7274 | 3.2859–3.3958 |

Mean-latency winner: **ish**; lowest observed mean: ish.

This deterministic local replay isolates harness overhead and uses no network or live model.
