---
name: redis-cluster-failover
description: Diagnose Redis Sentinel / Cluster split-brain, master-replica failover, and hash slot migrations.
compatibility: python >= 3.10
metadata:
  category: database
  tags: redis, sentinel, cluster, failover
---
# Redis Cluster Failover Protocol
## Invariants:
1. `min-replicas-to-write 1` and `min-replicas-max-lag 10` must be enabled to prevent split-brain data loss.
2. Quorum in Sentinel must be strictly $(N/2) + 1$.
3. Automatic failover timeout must be set between 5,000ms and 15,000ms.
