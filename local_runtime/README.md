# Local runtime

Compare the native ISh runtime with its Blackboard configuration using deterministic tool replay.

`run.py` owns the shared prompt, fixtures, correctness contract, timing, aggregation, and result writing. `ish_agent.py` and `ish_blackboard_agent.py` build the compared agents. The Blackboard condition uses the same deterministic replay and controls with an empty context; it measures the additional native configuration cost, not Blackboard retrieval quality.

Set `ISH_WHEEL` to the platform-compatible wheel built from `sdks/python` (the package named `ish` on PyPI is unrelated), then run:

```sh
export ISH_WHEEL=/path/to/platform-compatible/ish.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
uv run --no-sync python run.py
```

The benchmark uses no network or persistence, interleaves paired implementations in a seeded randomized order to reduce time-dependent order bias, and writes `results/local-runtime.json` and `results/local-runtime.md`.

<!-- latest-mean-metrics:start -->
## Latest mean token usage, wall time, and residual

🟩 marks the lowest mean residual; wall time is not winner-highlighted.

Deterministic local replay; no model calls, so token usage is unavailable and mean wall time equals measured residual. The displayed ISh and Blackboard means are from the saved 200-repetition run.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | — | 0.3054 | 🟩 **0.3054** |
| ISh Blackboard | — | 0.4051 | 0.4051 |


### How to interpret these means

This is a model-free orchestration replay, not a task-quality benchmark: both configurations use the same deterministic mock-model responses. Wall time equals residual here because there is no model time to subtract, and token usage is unavailable.
<!-- latest-mean-metrics:end -->
