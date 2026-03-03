"""
Drishti - Event Aggregator
PostgreSQL-based analytics queries.
Replaces file-based log reading from app6.py with proper SQL queries.
"""

from datetime import datetime, timedelta
from typing import Optional

from sqlalchemy import select, func, and_, distinct
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.event import Event
from app.models.camera import Camera


ALERT_EVENT_TYPES = {"restricted_breach", "loitering_alert"}


async def get_events_paginated(
    db: AsyncSession,
    event_type: Optional[str] = None,
    camera_id: Optional[int] = None,
    severity_min: Optional[int] = None,
    limit: int = 50,
    offset: int = 0,
) -> list[Event]:
    query = select(Event).order_by(Event.timestamp.desc())

    if event_type:
        query = query.where(Event.event_type == event_type)
    if camera_id:
        query = query.where(Event.camera_id == camera_id)
    if severity_min:
        query = query.where(Event.severity >= severity_min)

    query = query.limit(limit).offset(offset)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_recent_alerts(db: AsyncSession, limit: int = 30) -> list[Event]:
    query = (
        select(Event)
        .where(Event.event_type.in_(ALERT_EVENT_TYPES))
        .order_by(Event.timestamp.desc())
        .limit(limit)
    )
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_hourly_stats(db: AsyncSession, date: Optional[datetime] = None) -> list[dict]:
    if date is None:
        date = datetime.utcnow().date()

    start = datetime.combine(date, datetime.min.time())
    end = start + timedelta(days=1)

    query = (
        select(
            func.date_trunc("hour", Event.timestamp).label("hour"),
            Event.event_type,
            func.count().label("count"),
        )
        .where(and_(Event.timestamp >= start, Event.timestamp < end))
        .group_by("hour", Event.event_type)
        .order_by("hour")
    )
    result = await db.execute(query)
    rows = result.all()

    hourly: dict[str, dict] = {}
    for hour, event_type, count in rows:
        hour_key = hour.strftime("%H:00")
        if hour_key not in hourly:
            hourly[hour_key] = {"hour": hour_key, "total": 0}
        hourly[hour_key][event_type] = count
        hourly[hour_key]["total"] += count

    return list(hourly.values())


async def get_camera_stats(db: AsyncSession) -> list[dict]:
    query = (
        select(
            Event.camera_id,
            Event.event_type,
            func.count().label("count"),
        )
        .where(Event.camera_id.isnot(None))
        .group_by(Event.camera_id, Event.event_type)
    )
    result = await db.execute(query)
    rows = result.all()

    cam_stats: dict[int, dict] = {}
    for camera_id, event_type, count in rows:
        if camera_id not in cam_stats:
            cam_stats[camera_id] = {"camera_id": camera_id, "total_events": 0}
        cam_stats[camera_id][event_type] = count
        cam_stats[camera_id]["total_events"] += count

    return sorted(cam_stats.values(), key=lambda x: x["total_events"], reverse=True)


async def get_summary(db: AsyncSession) -> dict:
    today = datetime.utcnow().date()
    start_of_day = datetime.combine(today, datetime.min.time())

    total = await db.scalar(select(func.count()).select_from(Event))
    today_total = await db.scalar(
        select(func.count()).select_from(Event).where(Event.timestamp >= start_of_day)
    )
    alerts = await db.scalar(
        select(func.count()).select_from(Event).where(Event.event_type.in_(ALERT_EVENT_TYPES))
    )
    unique_faces = await db.scalar(
        select(func.count(distinct(Event.face_id))).select_from(Event).where(Event.face_id.isnot(None))
    )
    active_cameras = await db.scalar(
        select(func.count()).select_from(Camera).where(Camera.status == "running")
    )

    return {
        "total_events": total or 0,
        "today_events": today_total or 0,
        "alerts": alerts or 0,
        "unique_faces": unique_faces or 0,
        "active_cameras": active_cameras or 0,
    }
