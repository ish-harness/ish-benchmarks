---
name: docker-multistage-build
description: Create minimal, secure Docker images using multi-stage builds, distroless bases, and non-root users.
compatibility: python >= 3.10
metadata:
  category: devops
  tags: docker, containers, security, optimization
---
# Multi-Stage Dockerfile Hardening Standard
## Invariants:
1. Build tools, compilers, and dev dependencies must never exist in the final runtime container stage.
2. Final base image must be minimal (e.g. distroless or alpine) with zero known critical CVEs.
3. Container must run under a non-root `USER 10001:10001` directive.
