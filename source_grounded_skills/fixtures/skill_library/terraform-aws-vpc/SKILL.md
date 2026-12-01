---
name: terraform-aws-vpc
description: Architect and deploy AWS Multi-AZ VPC with public/private subnets, NAT gateways, and flow logs.
compatibility: python >= 3.10
metadata:
  category: cloud
  tags: aws, terraform, vpc, networking
---
# Terraform AWS VPC Architecture
## Invariants:
1. Minimum 3 Availability Zones per production VPC.
2. Private subnets route egress traffic through dedicated Multi-AZ NAT Gateways, never public routing tables.
3. VPC Flow Logs must be delivered to CloudWatch with a 90-day retention and encryption at rest.
