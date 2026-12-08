"""CipherQC API - FastAPI backend.

Developed by CipherQC.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from cipherqc import __version__


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    # Startup
    # ponytail: add database connection pool, Redis connection
    yield
    # Shutdown
    # ponytail: close connections


app = FastAPI(
    title="CipherQC API",
    description="Find quantum-vulnerable crypto and ship tested fixes. By CipherQC.",
    version=__version__,
    lifespan=lifespan,
)

# CORS for dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # ponytail: configure from env
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/api/health/db")
async def health_db() -> dict[str, str]:
    """Database health check."""
    # ponytail: implement actual DB check
    return {"status": "healthy"}


@app.get("/api/health/redis")
async def health_redis() -> dict[str, str]:
    """Redis health check."""
    # ponytail: implement actual Redis check
    return {"status": "healthy"}


# ponytail: include routers from cipherqc.api.routers
# app.include_router(orgs.router, prefix="/api/orgs", tags=["organizations"])
# app.include_router(repos.router, prefix="/api/repos", tags=["repositories"])
# app.include_router(scans.router, prefix="/api/scans", tags=["scans"])
# app.include_router(findings.router, prefix="/api/findings", tags=["findings"])
# app.include_router(fixes.router, prefix="/api/fixes", tags=["fixes"])
# app.include_router(reports.router, prefix="/api/reports", tags=["reports"])
# app.include_router(webhooks.router, prefix="/api/webhooks", tags=["webhooks"])
