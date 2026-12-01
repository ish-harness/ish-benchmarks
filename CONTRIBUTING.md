# Contributing to ISH Benchmarks (`ish-benchmarks`)

Thank you for contributing to **ISH Benchmarks**!

This repository contains the evaluation suites, comparative baselines, and scientific benchmark harnesses used to evaluate ISH against existing multi-agent and agent runtime frameworks.

---

## 1. Scientific Integrity & Fair Comparison Invariants

We hold all comparative evaluations to strict experimental standards:

1. **Parity Across Baselines**:
   - Every comparative evaluation between `ish` and external frameworks (LangGraph, Google ADK, DeepAgents, LangChain, etc.) must maintain **100% operational parity**:
     - Identical foundation models and model deployment endpoints.
     - Identical inference hyperparameters (sampling temperature, seed, max tokens).
     - Identical system prompt instructions and error-handling guidance.
     - Identical domain tools, sandboxes, and filesystem permissions.
     - Identical evaluation regexes, scoring metrics, and test cases.
2. **No Handicapping or Artificial Delays**:
   - Never add deliberate delays, artificial retries, or suboptimal prompts to external baselines.
   - Never give `ish` hidden or undocumented advantages, specialized hints, or privileged environment access during comparative trials.
3. **Reproducibility**:
   - All benchmark runs must output structured traces, token counts, latency timestamps, and execution logs allowing independent auditing and reproduction.

---

## 2. Directory Layout

- `longbench/`: Long-context multi-agent evaluations (e.g. THUDM LongBench-v2 sampled tasks).
- `tau2_official/`: Tool-use evaluations and multi-turn airline/telecom customer service benchmarks.
- `local_runtime/`: Micro-benchmarks measuring turn scheduling latency and runtime framework overhead.
- `workflow_engines/`: Durable workflow replay, checkpointing, and retry performance benchmarks.
- `tool_selection/`: High-volume tool discovery and dispatch evaluations.

---

## 3. Pull Request Guidelines

1. **Document Methodology**: When adding a new benchmark or modifying an existing evaluation, thoroughly document the methodology, data sources, baseline configs, and metric formulas in the scenario's README.
2. **Self-Contained Run Scripts**: Include clear shell scripts or runner commands (`run_all_benchmarks.sh`) allowing any contributor with the requisite model credentials to reproduce the experiment.
3. **Trace Preservation**: Store raw trace files in designated results directories adhering to existing naming and timestamp conventions.

---

## 4. Licensing

All benchmark code and datasets contributed to this repository are licensed under the **Apache License 2.0**.
