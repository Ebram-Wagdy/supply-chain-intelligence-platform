from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import get_settings
from app.database import engine, Base

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: verify DB connection (Alembic handles actual migrations)
    async with engine.begin() as conn:
        pass  # Will raise if DB is unreachable — fail fast on startup
    yield
    # Shutdown: dispose connection pool cleanly
    await engine.dispose()


app = FastAPI(
    title="Supply Chain Intelligence Platform",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers — we'll add more as we build each phase
# from app.routers import auth, products, suppliers, orders, chat, upload
# app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
# app.include_router(products.router, prefix="/api/products", tags=["products"])


@app.get("/health")
async def health():
    return {"status": "ok", "version": "0.1.0"}