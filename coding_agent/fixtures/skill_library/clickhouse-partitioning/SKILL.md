---
name: clickhouse-partitioning
description: Design ClickHouse MergeTree table engines, partition keys by month, and optimize mutation merges.
compatibility: python >= 3.10
metadata:
  category: database
  tags: clickhouse, analytics, mergetree, partitioning
---
# ClickHouse MergeTree Partitioning Architecture
## Invariants:
1. Partition key must use `toYYYYMM(event_date)` — NEVER partition by day or high-cardinality keys.
2. Order By key must start with lowest-cardinality filter columns to maximize sparse index skipping.
3. Mutations (`ALTER UPDATE/DELETE`) must be batched asynchronously; never run concurrent single-row mutations.
