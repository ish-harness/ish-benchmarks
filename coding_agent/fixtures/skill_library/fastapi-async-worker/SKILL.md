---
name: fastapi-async-worker
description: Build high-throughput async FastAPI services, asyncpg connection lifecycle, and background task queues.
compatibility: python >= 3.10
metadata:
  category: software-engineering
  tags: python, fastapi, asyncio, asyncpg
---
# FastAPI High-Throughput Async Architecture
## Invariants:
1. Never execute blocking I/O (e.g. `requests.get`, `time.sleep`) inside `async def` route handlers.
2. Use connection pooling via `lifespan` context manager; never instantiate database connections per-request.
3. Enforce strict Pydantic v2 validation models with `extra='forbid'` on all public ingress schemas.
