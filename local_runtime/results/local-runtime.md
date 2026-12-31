# Local runtime benchmark

Runs: 200; warmups: 20
Paired order randomized with seed: 20261107

| Implementation | Correct | Mean ms | p90 ms | 95% CI |
|---|---:|---:|---:|---:|
| ish | 200/200 | 2.5080 | 2.6176 | 2.4969–2.5192 |
| ish_blackboard | 200/200 | 4.2790 | 4.4277 | 4.2638–4.2951 |

Mean-latency winner: **ish**; lowest observed mean: ish.

This deterministic local replay isolates harness overhead and uses no network or live model.
