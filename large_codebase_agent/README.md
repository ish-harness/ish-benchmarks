# Large Codebase Coding Agent Benchmark

The shared model controls include medium reasoning effort, a 1,024-token output ceiling, zero transport retries, and a 20-request cap per agent turn.

Evaluates framework performance, token efficiency, and execution latency on a multi-file Python repository with realistic domain logic, configurations, repositories, and unit tests.

## Codebase Structure

The task workspace consists of 5 interrelated Python modules:
- `config.py`: Application billing configurations, tax rates, and thresholds.
- `models.py`: Domain data models (`Account`, `LineItem`, `Invoice`, `DiscountTier`).
- `storage.py`: Repository storage layer with error types and account state.
- `billing.py`: Core invoicing engine and tiered volume discount logic (contains defect).
- `test_billing.py`: Comprehensive unit test suite with boundary and tier validations.

## Experimental Parity Contract

This is a controlled internal code-editing workload, not an official benchmark leaderboard. The current comparison includes ISH, ISH with Blackboard, LangChain, DeepAgents, and Google ADK.
- **Same Prompts**: Byte-for-byte identical `PROMPT` and `SYSTEM` instructions across all frameworks.
- **Same Tools**: The same shared task tools, names, schemas, and behavior are passed to every adapter. DeepAgents retains any additional native tools it provides by design.
- **Same Model & Options**: `<BENCHMARK_MODEL>` on Azure AI Foundry with identical temperature and timeout.
- **Zero Hints / Zero Hardcoding**: No framework receives hints, custom prompts, or asymmetric tools.
- **Blackboard condition**: `ish_blackboard` is included as a separate ISh configuration using the same task, model, output limit, retry policy, tools, and grading. The task gives it no preloaded context; Blackboard behavior available through the framework can be used if relevant.

## Running

```sh
uv sync --frozen --python 3.13
uv pip install --python .venv/bin/python ish-harness==0.2.1   # ish is installed separately
uv run --no-sync python run.py
```

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks a supported winner only: all runs correct and a 95% bootstrap interval for the mean strictly below every other all-correct framework. No mark means no clear winner.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 10,179.5 | 6,595.7 | 111.4 |
| ISh Blackboard | 14,568.0 | 9,020.5 | 111.6 |
| LangChain ReAct | 11,905.8 | 8,703.8 | 898.5 |
| DeepAgents | 26,184.8 | 10,821.9 | 220.6 |
| Google ADK | 10,971.0 | 7,735.4 | 593.0 |


### How to interpret these means

Each value averages four repetitions of the multi-file defect-fix task. Check correctness and test results alongside token and time means. Wall time includes model waits; residual is wall time minus model-call time, so it includes non-model runtime and tool work rather than measuring pure framework execution.
<!-- latest-mean-metrics:end -->
