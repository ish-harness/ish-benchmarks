---
name: jwt-id-token-validation
description: Validate JWT identity and audience claims for ID tokens; a related skill, not access-token signing and lifetime policy.
compatibility: python >= 3.10
metadata:
  category: security
  tags: jwt, identity, audience, issuer
---
# JWT ID Token Validation
## Guidance
1. Check issuer and audience against the registered identity provider and client.
2. Use the ID-token-specific validation path; do not infer access-token signing or expiry settings from this guide.
3. Refer to the JWT hardening runbook for signing algorithms and access-token lifetime controls.
