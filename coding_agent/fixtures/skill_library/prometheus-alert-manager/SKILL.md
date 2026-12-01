---
name: prometheus-alert-manager
description: Author Prometheus alert rules, PromQL SLO thresholds, Alertmanager grouping, and inhibit rules.
compatibility: python >= 3.10
metadata:
  category: observability
  tags: prometheus, alertmanager, promql, monitoring
---
# Prometheus Alerting & SLO Definitions
## Invariants:
1. Alert on symptoms and SLO burn rates (e.g. multi-window burn rate), not raw component causes.
2. Inhibit downstream alert storms: if cluster node is `NotReady`, inhibit pod-down alerts for that node.
3. Every pageable alert must link directly to an operational runbook.
