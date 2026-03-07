"""
Drishti Intelligence Service - Zone Analytics
Zone-specific PostgreSQL queries for surveillance data.
"""

import logging
from datetime import datetime
from sqlalchemy import text

from app.db import get_session_factory

logger = logging.getLogger(__name__)


async def zone_entry_counts(
    time_from: datetime | None = None,
    time_to: datetime | None = None,
) -> dict[str, int]:
    """Count zone_entry events per zone."""
    factory = get_session_factory()
    async with factory() as session:
        where = "WHERE event_type = 'zone_entry'"
        params = {}
        if time_from:
            where += " AND timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"SELECT zone_name, COUNT(*) as cnt FROM events {where} AND zone_name IS NOT NULL GROUP BY zone_name"),
            params,
        )
        return {row.zone_name: row.cnt for row in result}


async def zone_breach_history(
    zone_name: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    limit: int = 50,
) -> list[dict]:
    """Get restricted breach events, optionally filtered by zone."""
    factory = get_session_factory()
    async with factory() as session:
        where = "WHERE event_type = 'restricted_breach'"
        params: dict = {"limit": limit}
        if zone_name:
            where += " AND zone_name = :zone_name"
            params["zone_name"] = zone_name
        if time_from:
            where += " AND timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"""
                SELECT id, timestamp, zone_name, face_id, person_name, severity, description
                FROM events {where}
                ORDER BY timestamp DESC LIMIT :limit
            """),
            params,
        )
        return [dict(row._mapping) for row in result]


async def busiest_zones(
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    limit: int = 10,
) -> list[dict]:
    """Get zones ranked by total events."""
    factory = get_session_factory()
    async with factory() as session:
        where = "WHERE zone_name IS NOT NULL"
        params: dict = {"limit": limit}
        if time_from:
            where += " AND timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"""
                SELECT zone_name, COUNT(*) as cnt
                FROM events {where}
                GROUP BY zone_name
                ORDER BY cnt DESC LIMIT :limit
            """),
            params,
        )
        return [{"zone_name": row.zone_name, "event_count": row.cnt} for row in result]


async def loitering_stats(
    time_from: datetime | None = None,
    time_to: datetime | None = None,
) -> list[dict]:
    """Get loitering alert stats per zone."""
    factory = get_session_factory()
    async with factory() as session:
        where = "WHERE event_type = 'loitering_alert'"
        params = {}
        if time_from:
            where += " AND timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"""
                SELECT zone_name, COUNT(*) as cnt, AVG(loitering_seconds) as avg_seconds
                FROM events {where} AND zone_name IS NOT NULL
                GROUP BY zone_name
                ORDER BY cnt DESC
            """),
            params,
        )
        return [
            {"zone_name": row.zone_name, "count": row.cnt, "avg_seconds": round(float(row.avg_seconds or 0), 1)}
            for row in result
        ]
