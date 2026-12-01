---
name: kafka-consumer-lag
description: Analyze Kafka consumer group lag, partition rebalancing storms, and offset commit protocols.
compatibility: python >= 3.10
metadata:
  category: streaming
  tags: kafka, streaming, lag, partitions
---
# Kafka Consumer Group Lag Management
## Invariants:
1. Total consumer lag across any partition must trigger high-priority alerts when exceeding 5,000 messages.
2. Consumer rebalance protocol should use CooperativeStickyAssignor to prevent stop-the-world pauses.
3. `max.poll.interval.ms` must exceed maximum possible message processing duration.

