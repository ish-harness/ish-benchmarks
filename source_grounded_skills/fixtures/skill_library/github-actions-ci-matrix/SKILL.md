---
name: github-actions-ci-matrix
description: Design high-performance GitHub Actions workflows with matrix builds, caching, and OIDC AWS credentials.
compatibility: python >= 3.10
metadata:
  category: devops
  tags: github-actions, ci-cd, automation, caching
---
# GitHub Actions CI Matrix Best Practices
## Invariants:
1. Use OpenID Connect (OIDC) to assume cloud roles; never store long-lived cloud credentials in GitHub Secrets.
2. Implement caching on dependencies (`actions/cache`) with deterministic lockfile keys.
3. Fail-fast must be disabled in matrix tests when comprehensive compatibility results are required.
