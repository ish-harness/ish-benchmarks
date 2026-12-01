---
name: postgresql-vacuum-tuning
description: Tune PostgreSQL autovacuum thresholds, prevent transaction ID wraparound, and resolve table bloat.
compatibility: python >= 3.10
metadata:
  category: database
  tags: postgres, vacuum, bloat, tuning
---
# PostgreSQL Autovacuum & Bloat Remediation
## Invariants:
1. `autovacuum_vacuum_scale_factor` must be lowered to 0.05 for high-write tables (>10M rows).
2. `autovacuum_freeze_max_age` must be monitored to trigger aggressive freeze before reaching 200M transactions.
3. Use pg_repack for bloat removal on active tables to avoid exclusive table locks.
