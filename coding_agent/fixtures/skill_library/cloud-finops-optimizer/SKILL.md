---
name: cloud-finops-optimizer
description: Analyze AWS/GCP cloud billing, eliminate unattached EBS volumes, and leverage spot/reserved instances.
compatibility: python >= 3.10
metadata:
  category: cloud
  tags: finops, cloud, cost, aws
---
# Cloud Cost Optimization (FinOps) Protocol
## Invariants:
1. Automated reaper jobs must terminate unattached EBS volumes and idle load balancers after 7 days.
2. Production non-critical workloads must maintain at least 40% Spot instance allocation with automated fallback.
3. Rightsize EC2/RDS instances with P95 CPU utilization below 15% over a 30-day window.
