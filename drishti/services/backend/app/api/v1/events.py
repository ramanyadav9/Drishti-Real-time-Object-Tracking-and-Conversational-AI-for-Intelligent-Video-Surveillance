"""
Drishti - Events API + SSE Stream
Ported from app6.py:1935-2053.
"""

import asyncio
import json

from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, User
from app.services.event_aggregator import get_events_paginated, get_recent_alerts
from app.services.event_processor import subscribe_sse, unsubscribe_sse

router = APIRouter(prefix="/events", tags=["events"])


def _format_event(e) -> dict:
    return {
        "id": e.id,
        "event_type": e.event_type,
        "timestamp": e.timestamp.isoformat() if e.timestamp else None,
        "camera_id": e.camera_id,
        "zone_id": e.zone_id,
        "zone_name": e.zone_name,
        "zone_type": e.zone_type,
        "face_id": e.face_id,
        "person_name": e.person_name,
        "posture": e.posture,
        "severity": e.severity,
        "description": e.description,
        "snapshot_path": e.snapshot_path,
        "loitering_seconds": e.loitering_seconds,
    }


@router.get("")
async def list_events(
    event_type: Optional[str] = None,
    camera_id: Optional[int] = None,
    severity_min: Optional[int] = None,
    limit: int = Query(default=50, le=200),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    events = await get_events_paginated(
        db, event_type=event_type, camera_id=camera_id,
        severity_min=severity_min, limit=limit, offset=offset,
    )
    return [_format_event(e) for e in events]


@router.get("/alerts")
async def list_alerts(
    limit: int = Query(default=30, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    alerts = await get_recent_alerts(db, limit=limit)
    return [_format_event(e) for e in alerts]


@router.get("/stream")
async def event_stream(token: str = Query(default=None)):
    """SSE endpoint - accepts token as query param since EventSource can't send headers."""
    from jose import JWTError, jwt as jose_jwt
    from app.config import get_settings
    _settings = get_settings()
    if not token:
        from fastapi import HTTPException
        raise HTTPException(status_code=401, detail="Token required")
    try:
        payload = jose_jwt.decode(token, _settings.jwt_secret, algorithms=[_settings.jwt_algorithm])
        _user_id = int(payload.get("sub"))
    except (JWTError, ValueError, TypeError):
        from fastapi import HTTPException
        raise HTTPException(status_code=401, detail="Invalid token")
    """SSE endpoint for real-time events."""

    async def generate():
        queue = subscribe_sse()
        try:
            while True:
                try:
                    data = await asyncio.wait_for(queue.get(), timeout=30.0)
                    yield f"data: {data}\n\n"
                except asyncio.TimeoutError:
                    yield f"data: {json.dumps({'type': 'heartbeat'})}\n\n"
        except asyncio.CancelledError:
            pass
        finally:
            unsubscribe_sse(queue)

    return StreamingResponse(generate(), media_type="text/event-stream")
