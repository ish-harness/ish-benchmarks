---
name: secrets-rotation-vault
description: Configure HashiCorp Vault dynamic database credentials, lease renewals, and automated key rotation.
compatibility: python >= 3.10
metadata:
  category: security
  tags: vault, secrets, rotation, credentials
---
# HashiCorp Vault Dynamic Credentials
## Invariants:
1. Static database passwords are prohibited; services must fetch ephemeral credentials with 1h TTL.
2. Applications must gracefully renew credential leases and handle credential recreation before TTL expiration.
3. Vault audit log must stream to an isolated, append-only security log bucket.
