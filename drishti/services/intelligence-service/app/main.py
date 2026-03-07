"""
Drishti Intelligence Service - FastAPI Application Entry Point
RAG-powered natural language query service for surveillance events.
Port 8100.
"""

import os
import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(name)s] %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

settings = get_settings()

# Background sync task handle
_sync_task: asyncio.Task | None = None


async def _periodic_sync():
    """Background task: periodically sync new events from PostgreSQL to ChromaDB."""
    from app.rag.embedding_service import sync_events_from_db
    while True:
        try:
            result = await sync_events_from_db()
            if result["synced"] > 0:
                logger.info(f"Periodic sync: {result['synced']} new events (total: {result['total']})")
        except Exception as e:
            logger.error(f"Periodic sync error: {e}")
        await asyncio.sleep(settings.sync_interval_seconds)


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _sync_task

    # Create data dirs
    os.makedirs(settings.chromadb_path, exist_ok=True)

    # Initialize ChromaDB
    from app.rag.chromadb_client import get_vectorstore
    get_vectorstore()
    logger.info("ChromaDB vectorstore initialized")

    # Initial event sync
    try:
        from app.rag.embedding_service import sync_events_from_db
        result = await sync_events_from_db()
        logger.info(f"Initial sync: {result['synced']} events embedded (total: {result['total']})")
    except Exception as e:
        logger.warning(f"Initial sync failed (DB may not be ready): {e}")

    # Start periodic sync
    _sync_task = asyncio.create_task(_periodic_sync())
    logger.info(f"Periodic sync started (interval: {settings.sync_interval_seconds}s)")

    yield

    # Shutdown
    if _sync_task:
        _sync_task.cancel()
        try:
            await _sync_task
        except asyncio.CancelledError:
            pass

    from app.db import dispose_engine
    await dispose_engine()
    logger.info("Intelligence service shutting down")


app = FastAPI(
    title="Drishti Intelligence Service",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.api.rag import router as rag_router
from app.api.reports import router as reports_router

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(reports_router)
