from contextlib import asynccontextmanager
from fastapi import FastAPI
import asyncpg


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pool = await asyncpg.create_pool(min_size=10, max_size=50)
    yield
    await app.state.pool.close()
