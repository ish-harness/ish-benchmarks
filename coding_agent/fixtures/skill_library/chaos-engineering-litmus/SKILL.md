---
name: chaos-engineering-litmus
description: Orchestrate chaos experiments, pod kill scenarios, network latency injection, and blast radius gating.
compatibility: python >= 3.10
metadata:
  category: devops
  tags: chaos, resilience, litmus, reliability
---
# Chaos Engineering Experiment Protocol
## Invariants:
1. Chaos experiments must only execute against services with active automated rollback and circuit breakers.
2. Abort experiment immediately if 99th percentile user error rate exceeds 0.5% during injection.
3. Verify that zero transactions are dropped or corrupted when master database pods are killed.
