"""
Drishti - FastAPI Application Entry Point
Creates the app with lifespan management, mounts all routers.
"""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import get_settings
from app.core.database import init_db, close_db, async_session_factory
from app.core.security import ensure_default_admin

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    os.makedirs(settings.data_dir, exist_ok=True)
    os.makedirs(settings.faces_dir, exist_ok=True)
    os.makedirs(settings.snapshots_dir, exist_ok=True)
    os.makedirs(settings.logs_dir, exist_ok=True)

    await init_db()

    async with async_session_factory() as session:
        await ensure_default_admin(session)

    # Start background event writer (drains thread-safe queue -> DB)
    from app.services.event_processor import start_event_writer, stop_event_writer
    start_event_writer()

    yield

    stop_event_writer()

    # Shutdown
    from app.services.camera_manager import get_all_processors
    for proc in get_all_processors().values():
        proc.stop()

    await close_db()


app = FastAPI(
    title=settings.app_name,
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

# Static files for face images and snapshots
if os.path.isdir(settings.data_dir):
    app.mount("/static/data", StaticFiles(directory=settings.data_dir), name="static-data")

# Import and mount routers
from app.api.v1.health import router as health_router
from app.api.v1.cameras import router as cameras_router
from app.api.v1.events import router as events_router
from app.api.v1.zones import router as zones_router
from app.api.v1.faces import router as faces_router
from app.api.v1.streams import router as streams_router
from app.api.v1.analytics import router as analytics_router
from app.api.v1.chat import router as chat_router
from app.api.v1.reports import router as reports_router

prefix = settings.api_v1_prefix

app.include_router(health_router, prefix=prefix)
app.include_router(cameras_router, prefix=prefix)
app.include_router(events_router, prefix=prefix)
app.include_router(zones_router, prefix=prefix)
app.include_router(faces_router, prefix=prefix)
app.include_router(streams_router, prefix=prefix)
app.include_router(analytics_router, prefix=prefix)
app.include_router(chat_router, prefix=prefix)
app.include_router(reports_router, prefix=prefix)


# Auth routes (login endpoint for JWT token)
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import User, verify_password, create_access_token, TokenResponse
from fastapi import HTTPException, status


@app.post(f"{prefix}/auth/login", response_model=TokenResponse)
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(User).where(User.username == form.username))
    user = result.scalar_one_or_none()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account disabled",
        )
    token = create_access_token(user)
    return TokenResponse(access_token=token)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
