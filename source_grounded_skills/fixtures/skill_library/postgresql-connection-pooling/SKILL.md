---
name: postgresql-connection-pooling
description: Configure PgBouncer transaction pooling, max client connections, and pool exhaustion alerts.
compatibility: python >= 3.10
metadata:
  category: database
  tags: postgres, pgbouncer, pooling, connections
---
# PostgreSQL Connection Pooling with PgBouncer
## Invariants:
1. Always use `pool_mode = transaction` for stateless microservices.
2. Max client connections must never exceed 80% of database memory buffer allocation.
3. Client query timeouts must be strictly enforced (max 5s in OLTP).

