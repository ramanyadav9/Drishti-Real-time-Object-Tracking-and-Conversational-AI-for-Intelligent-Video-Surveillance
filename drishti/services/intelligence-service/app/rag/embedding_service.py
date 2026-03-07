"""
Drishti Intelligence Service - Event Embedding Service
Reads events from PostgreSQL, converts to text, embeds into ChromaDB.
"""

import asyncio
import logging
from datetime import datetime
from sqlalchemy import text

from app.config import get_settings
from app.db import get_session_factory
from app.rag.chromadb_client import get_vectorstore, get_collection

logger = logging.getLogger(__name__)

# Track last synced event ID to avoid re-embedding
_last_synced_id: int = 0


def event_to_text(row: dict) -> str:
    """Convert an event database row to natural language text for embedding."""
    ts = row.get("timestamp", "unknown time")
    if isinstance(ts, datetime):
        ts = ts.strftime("%Y-%m-%d %H:%M:%S")

    event_type = row.get("event_type", "unknown")
    severity = row.get("severity", 1)
    camera_name = row.get("camera_name") or f"Camera #{row.get('camera_id', '?')}"
    zone_name = row.get("zone_name") or ""
    zone_type = row.get("zone_type") or ""
    face_id = row.get("face_id") or ""
    person_name = row.get("person_name") or ""
    posture = row.get("posture") or ""
    description = row.get("description") or ""
    loitering_secs = row.get("loitering_seconds")

    parts = [f"[{ts}] {event_type.replace('_', ' ').title()} event (severity {severity}) on {camera_name}"]

    if description:
        parts.append(f": {description}")

    details = []
    if face_id:
        name_str = f" ({person_name})" if person_name and person_name != face_id else ""
        details.append(f"Face ID {face_id}{name_str}")
    if posture:
        details.append(f"posture {posture}")
    if zone_name:
        details.append(f"Zone: {zone_name} ({zone_type})" if zone_type else f"Zone: {zone_name}")
    if loitering_secs:
        details.append(f"loitering {loitering_secs}s")

    if details:
        parts.append(". " + ", ".join(details) + ".")

    return "".join(parts)


def _build_metadata(row: dict) -> dict:
    """Build metadata dict for ChromaDB document."""
    meta = {}
    for key in ("id", "event_type", "severity", "camera_id", "zone_name", "face_id", "person_name"):
        val = row.get(key)
        if val is not None:
            meta[key] = str(val) if not isinstance(val, (int, float)) else val

    ts = row.get("timestamp")
    if isinstance(ts, datetime):
        meta["timestamp"] = ts.isoformat()
    elif ts:
        meta["timestamp"] = str(ts)

    return meta


async def sync_events_from_db() -> dict:
    """Sync new events from PostgreSQL into ChromaDB.
    Returns dict with sync stats.
    """
    global _last_synced_id

    factory = get_session_factory()
    synced = 0
    try:
        async with factory() as session:
            # Get events newer than last synced ID
            query = text("""
                SELECT e.id, e.event_type, e.timestamp, e.camera_id, e.zone_id,
                       e.zone_name, e.zone_type, e.face_id, e.person_name,
                       e.posture, e.severity, e.description, e.loitering_seconds,
                       c.name as camera_name
                FROM events e
                LEFT JOIN cameras c ON e.camera_id = c.id
                WHERE e.id > :last_id
                ORDER BY e.id ASC
                LIMIT 1000
            """)
            result = await session.execute(query, {"last_id": _last_synced_id})
            rows = result.mappings().all()

            if not rows:
                return {"synced": 0, "total": get_collection().count(), "last_id": _last_synced_id}

            vectorstore = get_vectorstore()
            texts = []
            metadatas = []
            ids = []

            for row in rows:
                row_dict = dict(row)
                text_content = event_to_text(row_dict)
                metadata = _build_metadata(row_dict)
                doc_id = f"event_{row_dict['id']}"

                texts.append(text_content)
                metadatas.append(metadata)
                ids.append(doc_id)

            await asyncio.to_thread(vectorstore.add_texts, texts=texts, metadatas=metadatas, ids=ids)
            synced = len(rows)
            _last_synced_id = rows[-1]["id"]
            logger.info(f"Synced {synced} events to ChromaDB (last_id={_last_synced_id})")

    except Exception as e:
        logger.error(f"Event sync failed: {e}")
        raise

    return {"synced": synced, "total": get_collection().count(), "last_id": _last_synced_id}


def get_sync_status() -> dict:
    return {
        "last_synced_id": _last_synced_id,
        "document_count": get_collection().count(),
    }
