"""
Drishti Intelligence Service - Event Statistics
Direct PostgreSQL queries for event analytics to supplement RAG context.
"""

import logging
from datetime import datetime
from sqlalchemy import text

from app.db import get_session_factory

logger = logging.getLogger(__name__)


async def count_events_by_type(time_from: datetime | None = None, time_to: datetime | None = None) -> dict[str, int]:
    factory = get_session_factory()
    async with factory() as session:
        where = ""
        params = {}
        if time_from:
            where += " WHERE timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to" if where else " WHERE timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"SELECT event_type, COUNT(*) as cnt FROM events{where} GROUP BY event_type"),
            params,
        )
        return {row.event_type: row.cnt for row in result}


async def count_events_by_timerange(time_from: datetime, time_to: datetime) -> int:
    factory = get_session_factory()
    async with factory() as session:
        result = await session.execute(
            text("SELECT COUNT(*) as cnt FROM events WHERE timestamp >= :t_from AND timestamp <= :t_to"),
            {"t_from": time_from, "t_to": time_to},
        )
        return result.scalar() or 0


async def get_severity_distribution(time_from: datetime | None = None, time_to: datetime | None = None) -> dict[int, int]:
    factory = get_session_factory()
    async with factory() as session:
        where = ""
        params = {}
        if time_from:
            where += " WHERE timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to" if where else " WHERE timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"SELECT severity, COUNT(*) as cnt FROM events{where} GROUP BY severity ORDER BY severity"),
            params,
        )
        return {row.severity: row.cnt for row in result}


async def get_peak_hours(time_from: datetime | None = None, time_to: datetime | None = None) -> list[dict]:
    factory = get_session_factory()
    async with factory() as session:
        where = ""
        params = {}
        if time_from:
            where += " WHERE timestamp >= :t_from"
            params["t_from"] = time_from
        if time_to:
            where += " AND timestamp <= :t_to" if where else " WHERE timestamp <= :t_to"
            params["t_to"] = time_to

        result = await session.execute(
            text(f"""
                SELECT EXTRACT(HOUR FROM timestamp) as hour, COUNT(*) as cnt
                FROM events{where}
                GROUP BY EXTRACT(HOUR FROM timestamp)
                ORDER BY cnt DESC
                LIMIT 5
            """),
            params,
        )
        return [{"hour": int(row.hour), "count": row.cnt} for row in result]


async def get_total_events() -> int:
    factory = get_session_factory()
    async with factory() as session:
        result = await session.execute(text("SELECT COUNT(*) FROM events"))
        return result.scalar() or 0


async def get_stats_for_query(query_meta) -> dict:
    """Build stats dict relevant to a parsed query for context building."""
    stats = {}
    try:
        event_counts = await count_events_by_type(query_meta.time_from, query_meta.time_to)
        if event_counts:
            stats["event_counts"] = event_counts
            stats["total_events"] = sum(event_counts.values())

        if query_meta.time_from and query_meta.time_to:
            sev = await get_severity_distribution(query_meta.time_from, query_meta.time_to)
            if sev:
                stats["severity_distribution"] = sev
    except Exception as e:
        logger.warning(f"Failed to fetch stats: {e}")

    return stats
