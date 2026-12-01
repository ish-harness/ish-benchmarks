---
name: elasticsearch-sharding
description: Tune Elasticsearch shard allocation, Index Lifecycle Management (ILM), and hot/warm tiering.
compatibility: python >= 3.10
metadata:
  category: search
  tags: elasticsearch, sharding, ilm, storage
---
# Elasticsearch Sharding & ILM Strategy
## Invariants:
1. Shard sizes must be maintained between 20GB and 50GB.
2. Total shards per node must remain under 20 shards per GB of heap.
3. Hot tier indices roll over based on either 30GB size or 24h age, transitioning to warm tier after 7 days.
