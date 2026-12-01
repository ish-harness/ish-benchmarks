---
name: kubernetes-hpa-tuning
description: Configure and tune Kubernetes Horizontal Pod Autoscaler (HPA), metrics-server thresholds, and cooldowns.
compatibility: python >= 3.10
metadata:
  category: infrastructure
  tags: k8s, hpa, autoscaling, metrics
---
# Kubernetes HPA Tuning Guide
## Invariants:
1. Target CPU utilization must never exceed 80% to avoid cascade thrashing during rebalancing.
2. Scale-down stabilization window must be at least 300 seconds to prevent pod flapping.
3. Custom metrics must define container-level resource targets, not cluster-aggregate averages.

## Operational Protocol:
- Verify metrics-server health via `kubectl top nodes` and `kubectl top pods`.
- Calculate target average utilization using peak historical RPS divided by single-pod saturation point.
- Implement memory-based HPA with extreme caution; memory leaks will trigger permanent maximum replica scaling.
