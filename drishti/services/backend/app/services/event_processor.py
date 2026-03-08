"""
Drishti - Event Processor
Handles event persistence to PostgreSQL and SSE broadcasting.
Uses a thread-safe queue so worker threads never touch async DB directly.
"""

import asyncio
import json
import logging
import queue
from datetime import datetime
from typing import Optional

from app.core.database import async_session_factory
from app.models.event import Event

logger = logging.getLogger(__name__)

# SSE subscribers: list of asyncio.Queue objects
_sse_subscribers: list[asyncio.Queue] = []

# Thread-safe queue for events from processor threads
_event_queue: queue.Queue = queue.Queue(maxsize=1000)

# Background task handle
_writer_task: Optional[asyncio.Task] = None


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


def queue_event(**kwargs):
    """Thread-safe: put event data into the queue for async DB write.
    Called from processor worker threads."""
    kwargs.setdefault("timestamp", datetime.utcnow())
    try:
        _event_queue.put_nowait(kwargs)
    except queue.Full:
        logger.warning("Event queue full, dropping event")


async def _write_events_from_queue():
    """Background task: drain the queue and write events to DB on the main loop."""
    while True:
        events_to_write = []
        # Drain all pending events
        while not _event_queue.empty():
            try:
                events_to_write.append(_event_queue.get_nowait())
            except queue.Empty:
                break

        if events_to_write:
            try:
                async with async_session_factory() as session:
                    for kwargs in events_to_write:
                        event = Event(
                            event_type=kwargs.get("event_type", "unknown"),
                            timestamp=kwargs.get("timestamp", datetime.utcnow()),
                            camera_id=kwargs.get("camera_id"),
                            zone_id=kwargs.get("zone_id"),
                            zone_name=kwargs.get("zone_name"),
                            zone_type=kwargs.get("zone_type"),
                            face_id=kwargs.get("face_id"),
                            person_name=kwargs.get("person_name"),
                            posture=kwargs.get("posture"),
                            severity=kwargs.get("severity", 1),
                            description=kwargs.get("description"),
                            snapshot_path=kwargs.get("snapshot_path"),
                            loitering_seconds=kwargs.get("loitering_seconds"),
                            metadata_json=kwargs.get("metadata_json"),
                        )
                        session.add(event)

                        # Broadcast to SSE immediately
                        event_data = {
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

                    await session.commit()
            except Exception as e:
                logger.error(f"Failed to write {len(events_to_write)} events: {e}")

        await asyncio.sleep(0.1)  # Check queue 10 times/sec


def start_event_writer():
    """Start the background event writer task. Call from app lifespan startup."""
    global _writer_task
    _writer_task = asyncio.create_task(_write_events_from_queue())
    logger.info("Event writer background task started")


def stop_event_writer():
    """Stop the background event writer task."""
    global _writer_task
    if _writer_task:
        _writer_task.cancel()
        _writer_task = None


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
    """Direct async event creation - safe to call from the main event loop only.
    For worker threads, use queue_event() instead."""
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

    if event_type == "occupancy_summary":
        count = kwargs.get("person_count", 0)
        total = kwargs.get("total_unique", 0)
        return f"{count} people in frame, {total} total unique tracked"

    return f"Event: {event_type}"
