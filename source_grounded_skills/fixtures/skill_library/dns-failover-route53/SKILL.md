---
name: dns-failover-route53
description: Architect AWS Route53 DNS failover, health checks, weighted latency routing, and DNS TTL tuning.
compatibility: python >= 3.10
metadata:
  category: networking
  tags: route53, dns, aws, failover
---
# Route53 Multi-Region DNS Failover
## Invariants:
1. Failover record sets must use an aggressive TTL of 60 seconds or less to minimize DNS propagation delay.
2. Health checks must require at least 3 consecutive failures across distinct geographic probe locations.
3. String matching on health check response bodies is required to prevent false positives from 200 OK error pages.
