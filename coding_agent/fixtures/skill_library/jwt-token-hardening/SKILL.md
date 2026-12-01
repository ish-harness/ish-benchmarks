---
name: jwt-token-hardening
description: Harden JWT authentication, prevent algorithm confusion attacks, and enforce asymmetric RS256/EdDSA signing.
compatibility: python >= 3.10
metadata:
  category: security
  tags: jwt, auth, crypto, security
---
# JWT Hardening & Cryptographic Hygiene
## Invariants:
1. Explicitly verify the `alg` header matches expected algorithm (e.g. `RS256`); reject `none` and symmetric fallback.
2. JWT expiration (`exp`) must not exceed 15 minutes for access tokens; use rotating refresh tokens in HttpOnly cookies.
3. Validate audience (`aud`) and issuer (`iss`) claims on every verification step.

