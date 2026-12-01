---
name: graphql-depth-limiting
description: Secure GraphQL APIs against denial-of-service, nested query depth attacks, and N+1 query loops.
compatibility: python >= 3.10
metadata:
  category: security
  tags: graphql, security, api, dataloader
---
# GraphQL Query Complexity & Depth Limiting
## Invariants:
1. Query depth must be hard-limited to a maximum of 6 nested levels.
2. Enforce query complexity budget analysis before execution; reject queries exceeding 1000 complexity points.
3. Every relational field resolver must utilize DataLoader to eliminate N+1 database queries.
