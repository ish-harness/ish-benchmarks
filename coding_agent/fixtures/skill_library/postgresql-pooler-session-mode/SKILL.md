---
name: postgresql-pooler-session-mode
description: Review PgBouncer session pooling for applications that require session state; a related skill, not OLTP transaction-pool controls.
compatibility: python >= 3.10
metadata:
  category: database
  tags: postgres, pgbouncer, session, pooling
---
# PgBouncer Session Pooling
## Guidance
1. Session pooling preserves connection state for legacy applications but reduces multiplexing.
2. Confirm session-level features are required before choosing this mode.
3. This guide does not define stateless OLTP transaction-pooling query limits; use the connection-pooling runbook.
