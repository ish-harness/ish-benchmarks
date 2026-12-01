# Agent Guidelines & Operational Manual (`AGENTS.md`)

This document is the operational manual and specification for AI coding agents operating within the `ish-benchmarks` repository.

---

## 1. Scope & Scientific Mission

`ish-benchmarks` evaluates performance, token efficiency, memory isolation, and scheduling latency for autonomous agent harnesses.

---

## 2. Invariants & Rules for AI Agents

1. **Benchmark Parity & Scientific Integrity**:
   - All comparative evaluations between `ish` and external frameworks (LangGraph, Google ADK, DeepAgents, LangChain) must maintain **100% operational parity**:
     - Identical foundation models and model deployment endpoints.
     - Identical inference hyperparameters (sampling temperature, seed, limits).
     - Identical system prompt instructions and error-handling guidance.
     - Identical domain tools and environment sandbox constraints.
     - Identical evaluation regexes and scoring rubrics.
   - **Never** add deliberate delays, inefficient prompts, or handicaps to external baselines.
   - **Never** give `ish` specialized prompts, undocumented tools, or privileged access during comparative trials.
2. **Result Integrity & Trace Recording**:
   - Do not hand-edit or fabricate benchmark result summaries (`mean_stats.py`, summary tables, or markdown reports).
   - All aggregate figures must be computed directly from raw, recorded SQLite or JSON trace files.
3. **Artifact Isolation**:
   - Keep large trace files, database checkpoints, and virtual environments (`.venv/`) out of git commits.
   - Never commit API keys or authentication headers in trace files or benchmark configs.
