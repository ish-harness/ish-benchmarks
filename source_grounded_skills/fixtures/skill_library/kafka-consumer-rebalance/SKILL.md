---
name: kafka-consumer-rebalance
description: Diagnose Kafka group churn and cooperative rebalances; a related skill for assignment stability, not lag alert thresholds.
compatibility: python >= 3.10
metadata:
  category: streaming
  tags: kafka, rebalance, cooperative, consumers
---
# Kafka Consumer Rebalance Diagnostics
## Guidance
1. Compare rebalance duration and frequency before changing partition assignment.
2. Use CooperativeStickyAssignor only after verifying every group member supports cooperative rebalancing.
3. Do not change lag alert thresholds from this skill; consult the consumer lag runbook.
