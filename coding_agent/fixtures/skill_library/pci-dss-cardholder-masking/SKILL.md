---
name: pci-dss-cardholder-masking
description: Enforce PCI-DSS v4 compliance, Primary Account Number (PAN) tokenization, and CVV zero-retention.
compatibility: python >= 3.10
metadata:
  category: security
  tags: pci-dss, compliance, pan, tokenization
---
# PCI-DSS Cardholder Data Protection
## Invariants:
1. CVV/CVC/CID must NEVER be stored under any circumstances, even encrypted, post-authorization (Req 3.2).
2. PAN must be rendered unreadable anywhere stored via tokenization or strong truncated masking (Req 3.4).
3. Any system component processing unencrypted PAN falls strictly within Cardholder Data Environment (CDE) scope.
