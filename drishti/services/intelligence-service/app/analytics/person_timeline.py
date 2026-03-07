"""
Drishti Intelligence Service - Person Timeline Analytics
Person tracking queries: movement history, face sightings, zone visits.
"""

import logging
from datetime import datetime
from sqlalchemy import text

from app.db import get_session_factory

logger = logging.getLogger(__name__)


async def person_movement_history(
    face_id: str | None = None,
    person_name: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    limit: int = 50,
) -> list[dict]:
    """Get movement history for a specific person."""
    factory = get_session_factory()
    async with factory() as session:
        conditions = []
        params: dict = {"limit": limit}

        if face_id:
            conditions.append("face_id = :face_id")
            params["face_id"] = face_id
        if person_name:
            conditions.append("person_name ILIKE :person_name")
            params["person_name"] = f"%{person_name}%"
        if time_from:
            conditions.append("timestamp >= :t_from")
            params["t_from"] = time_from
        if time_to:
            conditions.append("timestamp <= :t_to")
            params["t_to"] = time_to

        if not conditions:
            return []

        where = "WHERE " + " AND ".join(conditions)

        result = await session.execute(
            text(f"""
                SELECT id, event_type, timestamp, zone_name, posture, description,
                       face_id, person_name
                FROM events {where}
                ORDER BY timestamp DESC LIMIT :limit
            """),
            params,
        )
        return [dict(row._mapping) for row in result]


async def face_sightings(
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    limit: int = 20,
) -> list[dict]:
    """Get face sighting counts grouped by face_id."""
    factory = get_session_factory()
    async with factory() as session:
        where = "WHERE face_id IS NOT NULL"
        params: dict = {"limit": limit}
        if time_from:
            where += " AND timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"""
                SELECT face_id, person_name, COUNT(*) as sightings,
                       MIN(timestamp) as first_seen, MAX(timestamp) as last_seen
                FROM events {where}
                GROUP BY face_id, person_name
                ORDER BY sightings DESC LIMIT :limit
            """),
            params,
        )
        return [
            {
                "face_id": row.face_id,
                "person_name": row.person_name,
                "sightings": row.sightings,
                "first_seen": row.first_seen.isoformat() if row.first_seen else None,
                "last_seen": row.last_seen.isoformat() if row.last_seen else None,
            }
            for row in result
        ]


async def person_zone_visits(
    face_id: str | None = None,
    person_name: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
) -> list[dict]:
    """Get zones visited by a specific person."""
    factory = get_session_factory()
    async with factory() as session:
        conditions = ["zone_name IS NOT NULL"]
        params = {}

        if face_id:
            conditions.append("face_id = :face_id")
            params["face_id"] = face_id
        if person_name:
            conditions.append("person_name ILIKE :person_name")
            params["person_name"] = f"%{person_name}%"
        if time_from:
            conditions.append("timestamp >= :t_from")
            params["t_from"] = time_from
        if time_to:
            conditions.append("timestamp <= :t_to")
            params["t_to"] = time_to

        if not face_id and not person_name:
            return []

        where = "WHERE " + " AND ".join(conditions)

        result = await session.execute(
            text(f"""
                SELECT zone_name, COUNT(*) as visits,
                       MIN(timestamp) as first_visit, MAX(timestamp) as last_visit
                FROM events {where}
                GROUP BY zone_name
                ORDER BY visits DESC
            """),
            params,
        )
        return [
            {
                "zone_name": row.zone_name,
                "visits": row.visits,
                "first_visit": row.first_visit.isoformat() if row.first_visit else None,
                "last_visit": row.last_visit.isoformat() if row.last_visit else None,
            }
            for row in result
        ]
