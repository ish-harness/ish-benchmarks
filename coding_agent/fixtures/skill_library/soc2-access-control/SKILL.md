---
name: soc2-access-control
description: Implement SOC2 Type II access controls, Role-Based Access Control (RBAC), and audit logging.
compatibility: python >= 3.10
metadata:
  category: security
  tags: soc2, compliance, rbac, iam
---
# SOC2 Type II Access Control Guidelines
## Invariants:
1. Zero standing administrative privileges: all production access must require just-in-time (JIT) approval.
2. Multi-factor authentication (MFA) must be enforced across all identity providers via WebAuthn/FIDO2.
3. Audit logs for role modifications and user provisioning must be immutable and retained for 365 days.
