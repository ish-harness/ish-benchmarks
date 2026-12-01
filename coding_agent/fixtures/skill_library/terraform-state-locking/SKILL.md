---
name: terraform-state-locking
description: Configure S3 remote state backends with DynamoDB locking, encryption, and state migration safety.
compatibility: python >= 3.10
metadata:
  category: cloud
  tags: terraform, state, s3, dynamodb
---
# Terraform State Locking & Backend Safety
## Invariants:
1. Every state bucket must have versioning enabled and MFA delete configured.
2. DynamoDB lock table must specify LockID as partition key.
3. Never force-unlock without verifying active CI pipeline process ID.
