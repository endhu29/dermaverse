"""FastAPI application entry point for Dermaverse."""

import sys
from contextlib import asynccontextmanager
from pathlib import Path

# Allow both `uvicorn app.main:app` (from backend/) and `uvicorn backend.app.main:app` (from root).
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fastapi import FastAPI  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402

from backend.app.core.config import settings  # noqa: E402
from backend.app.core.database import init_db  # noqa: E402
from backend.app.routes import (  # noqa: E402
    admin,
    analyses,
    auth,
    concerns,
    history,
    recommendations,
    uploads,
    users,
)

@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    lifespan=lifespan,
    title="Dermaverse API",
    version="0.2.0",
    description="AI-powered skin analysis and personalised skincare recommendation API.",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(uploads.router, prefix="/api")
app.include_router(analyses.router, prefix="/api")
app.include_router(history.router, prefix="/api")
app.include_router(recommendations.router, prefix="/api")
app.include_router(concerns.router, prefix="/api")
app.include_router(admin.router, prefix="/api")


@app.get("/health", tags=["system"], summary="Service health check")
def health_check() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}
