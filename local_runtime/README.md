# Local runtime

Compare the native ISh runtime with its Blackboard configuration using deterministic tool replay.

`run.py` owns the shared prompt, fixtures, correctness contract, timing, aggregation, and result writing. `ish_agent.py` and `ish_blackboard_agent.py` build the compared agents. The Blackboard condition uses the same deterministic replay and controls with an empty context; it measures the additional native configuration cost, not Blackboard retrieval quality.

ISh is installed separately from PyPI as `ish-harness` (import name `ish`), then run:

```sh
uv sync --frozen
uv pip install --python .venv/bin/python ish-harness==0.2.1
uv run --no-sync python run.py
```

The benchmark uses no network or persistence, interleaves paired implementations in a seeded randomized order to reduce time-dependent order bias, and writes `results/local-runtime.json` and `results/local-runtime.md`.

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Deterministic local replay; no model calls, so token usage is unavailable and mean wall time equals measured residual. The displayed ISh and Blackboard means are from the saved 200-repetition run.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | — | 2.5080 | 🟩 **2.5080** |
| ISh Blackboard | — | 4.2790 | 4.2790 |


### How to interpret these means

This is a model-free orchestration replay, not a task-quality benchmark: both configurations use the same deterministic mock-model responses. Wall time equals residual here because there is no model time to subtract, and token usage is unavailable.
<!-- latest-mean-metrics:end -->
