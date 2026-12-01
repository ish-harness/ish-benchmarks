---
name: api-rate-limiting
description: Implement token bucket and sliding window rate limiting via Redis, HTTP 429 responses, and headers.
compatibility: python >= 3.10
metadata:
  category: networking
  tags: rate-limiting, redis, api, dos-protection
---
# API Rate Limiting & Abuse Prevention
## Invariants:
1. Use Redis Lua script for atomic sliding window token decrement to eliminate race conditions.
2. Always return standard rate-limit headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`.
3. Exempt internal health probes (`/healthz`, `/livez`) from rate limiting.
