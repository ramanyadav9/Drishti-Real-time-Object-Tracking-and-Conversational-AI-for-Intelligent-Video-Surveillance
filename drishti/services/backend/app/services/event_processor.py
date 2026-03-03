"""
Drishti - Event Processor
Handles event persistence to PostgreSQL and SSE broadcasting.
"""

import asyncio
import json
from datetime import datetime
from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session_factory
from app.models.event import Event
from app.config import get_settings

settings = get_settings()

# SSE subscribers: list of asyncio.Queue objects
_sse_subscribers: list[asyncio.Queue] = []


def subscribe_sse() -> asyncio.Queue:
    q: asyncio.Queue = asyncio.Queue(maxsize=100)
    _sse_subscribers.append(q)
    return q


def unsubscribe_sse(q: asyncio.Queue):
    if q in _sse_subscribers:
        _sse_subscribers.remove(q)


async def _broadcast_sse(event_data: dict):
    payload = json.dumps(event_data, default=str)
    for q in list(_sse_subscribers):
        try:
            q.put_nowait(payload)
        except asyncio.QueueFull:
            pass  # drop if subscriber is slow


async def create_event(
    event_type: str,
    camera_id: Optional[int] = None,
    zone_id: Optional[int] = None,
    zone_name: Optional[str] = None,
    zone_type: Optional[str] = None,
    face_id: Optional[str] = None,
    person_name: Optional[str] = None,
    posture: Optional[str] = None,
    severity: int = 1,
    description: Optional[str] = None,
    snapshot_path: Optional[str] = None,
    loitering_seconds: Optional[int] = None,
    metadata_json: Optional[dict] = None,
) -> Event:
    """Persist an event to PostgreSQL and broadcast via SSE."""
    event = Event(
        event_type=event_type,
        timestamp=datetime.utcnow(),
        camera_id=camera_id,
        zone_id=zone_id,
        zone_name=zone_name,
        zone_type=zone_type,
        face_id=face_id,
        person_name=person_name,
        posture=posture,
        severity=severity,
        description=description,
        snapshot_path=snapshot_path,
        loitering_seconds=loitering_seconds,
        metadata_json=metadata_json,
    )

    async with async_session_factory() as session:
        session.add(event)
        await session.commit()
        await session.refresh(event)

    # Broadcast to SSE subscribers
    event_data = {
        "id": event.id,
        "event_type": event.event_type,
        "timestamp": event.timestamp.isoformat(),
        "camera_id": event.camera_id,
        "zone_name": event.zone_name,
        "face_id": event.face_id,
        "person_name": event.person_name,
        "posture": event.posture,
        "severity": event.severity,
        "description": event.description,
    }
    await _broadcast_sse(event_data)

    return event


def build_description(event_type: str, **kwargs) -> str:
    """Build human-readable description from event type and data."""
    if event_type == "detection":
        name = kwargs.get("person_name", "Unknown")
        face_id = kwargs.get("face_id", "")
        return f"Person detected: {name} (ID: {face_id})"

    if event_type == "state_change":
        detail = kwargs.get("detail", "")
        return detail or "State change detected"

    if event_type == "zone_entry":
        zone = kwargs.get("zone_name", "Unknown Zone")
        return f"Person entered {zone}"

    if event_type == "zone_exit":
        zone = kwargs.get("zone_name", "Unknown Zone")
        return f"Person left {zone}"

    if event_type == "restricted_breach":
        zone = kwargs.get("zone_name", "Unknown Zone")
        return f"RESTRICTED AREA BREACH in {zone}. Immediate action required."

    if event_type == "loitering_alert":
        zone = kwargs.get("zone_name", "Unknown Zone")
        seconds = kwargs.get("loitering_seconds", 0)
        return f"Loitering detected in {zone} for {seconds}s"

    return f"Event: {event_type}"
