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
export ISH_WHEEL=/path/to/target/wheels/ish-0.1.0-cp310-abi3-macosx_11_0_arm64.whl
uv sync
uv pip install --python .venv/bin/python "$ISH_WHEEL"
uv run --no-sync python run.py
```

<!-- latest-mean-metrics:start -->
## Latest mean tokens, wall time, residual

🟩 marks the lowest mean token usage or residual; wall time is not winner-highlighted.

Latest saved result summary; means are across four repetitions per framework.

| Framework | Mean token usage | Mean wall time (ms) | Mean residual (ms) |
|---|---:|---:|---:|
| ISh | 🟩 **9,235.0** | 8,034.6 | 98.4 |
| ISh Blackboard | 13,085.8 | 7,991.1 | 108.1 |
| LangChain ReAct | 10,338.2 | 8,151.9 | 261.2 |
| DeepAgents | 25,466.2 | 9,943.2 | 181.3 |
| Google ADK | 10,107.2 | 8,028.6 | 🟩 **95.7** |


### How to interpret these means

Each value averages four repetitions of the multi-file defect-fix task. Check correctness and test results alongside token and time means. Wall time includes model waits; residual is wall time minus model-call time, so it includes non-model runtime and tool work rather than measuring pure framework execution.
<!-- latest-mean-metrics:end -->
