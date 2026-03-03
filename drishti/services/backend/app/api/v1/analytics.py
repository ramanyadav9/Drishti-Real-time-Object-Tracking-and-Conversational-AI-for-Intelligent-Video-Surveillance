"""
Drishti - Analytics API
Ported from app6.py:796-1017 stats queries.
Uses PostgreSQL instead of file-based log parsing.
"""

from fastapi import APIRouter, Depends, Query
from typing import Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, User
from app.services.event_aggregator import (
    get_hourly_stats,
    get_camera_stats,
    get_summary,
)

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
async def analytics_summary(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_summary(db)


@router.get("/hourly")
async def hourly_analytics(
    date: Optional[str] = Query(None, description="Date in YYYY-MM-DD format"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    target_date = None
    if date:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    return await get_hourly_stats(db, target_date)


@router.get("/cameras")
async def camera_analytics(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_camera_stats(db)
