"""
Drishti Intelligence Service - MCP Tools
LangChain tools that give the LLM precise SQL-backed data retrieval.
Each tool wraps analytics functions and returns formatted text for LLM context.
"""

import json
import logging
from datetime import datetime, timedelta

from app.analytics.event_stats import (
    count_events_by_type,
    count_events_by_timerange,
    get_severity_distribution,
    get_peak_hours,
    get_total_events,
)
from app.analytics.person_timeline import (
    person_movement_history,
    face_sightings,
    person_zone_visits,
)
from app.analytics.zone_analytics import (
    zone_entry_counts,
    zone_breach_history,
    busiest_zones,
    loitering_stats,
)
from app.db import get_session_factory
from sqlalchemy import text

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Context budget — prevents tool output from overwhelming LLM context
# ---------------------------------------------------------------------------
MAX_TOOL_CHARS = 1500        # Max chars per tool output
MAX_ROWS_PER_TOOL = 10       # Max rows returned from SQL queries
MAX_TOTAL_CONTEXT = 4000     # Max total chars across all tools combined


def _truncate(text: str, max_chars: int = MAX_TOOL_CHARS) -> str:
    """Truncate tool output to stay within context budget."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + f"\n... (truncated, {len(text) - max_chars} chars omitted)"


# ---------------------------------------------------------------------------
# Time range helper
# ---------------------------------------------------------------------------

def parse_time_range(time_range: str) -> tuple[datetime | None, datetime | None]:
    """Parse a human-friendly time range string into (from, to) datetimes."""
    now = datetime.utcnow()
    tr = time_range.lower().strip()

    if tr in ("all", "", "none"):
        return None, None
    if tr == "today":
        return now.replace(hour=0, minute=0, second=0, microsecond=0), now
    if tr == "yesterday":
        start = (now - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        end = (now - timedelta(days=1)).replace(hour=23, minute=59, second=59, microsecond=0)
        return start, end
    if tr == "last hour":
        return now - timedelta(hours=1), now
    if tr in ("last 24 hours", "last 24h"):
        return now - timedelta(hours=24), now
    if tr == "last 6 hours":
        return now - timedelta(hours=6), now
    if tr == "last 12 hours":
        return now - timedelta(hours=12), now
    if tr == "this week":
        return now - timedelta(days=now.weekday()), now
    if tr == "last week":
        start = now - timedelta(days=now.weekday() + 7)
        end = now - timedelta(days=now.weekday())
        return start, end
    if tr == "last 48 hours":
        return now - timedelta(hours=48), now

    return None, None


def _fmt_ts(ts) -> str:
    """Format a timestamp for display."""
    if isinstance(ts, datetime):
        return ts.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(ts, str):
        return ts
    return str(ts) if ts else "N/A"


# ---------------------------------------------------------------------------
# Tool: Event Statistics
# ---------------------------------------------------------------------------

async def tool_event_stats(time_from: datetime | None = None, time_to: datetime | None = None) -> str:
    """Get event counts by type, severity distribution, and peak hours."""
    lines = ["## Event Statistics"]

    event_counts = await count_events_by_type(time_from, time_to)
    if event_counts:
        total = sum(event_counts.values())
        lines.append(f"Total events: {total}")
        lines.append("Events by type:")
        for etype, cnt in sorted(event_counts.items(), key=lambda x: -x[1]):
            lines.append(f"  - {etype}: {cnt}")
    else:
        lines.append("No events found in this period.")
        return "\n".join(lines)

    sev = await get_severity_distribution(time_from, time_to)
    if sev:
        lines.append("Severity distribution:")
        for s, cnt in sorted(sev.items()):
            label = {1: "Low", 2: "Low-Medium", 3: "Medium", 4: "Medium-High",
                     5: "High", 6: "High", 7: "High", 8: "Critical",
                     9: "Critical", 10: "Emergency"}.get(s, f"Level {s}")
            lines.append(f"  - Severity {s} ({label}): {cnt}")

    peaks = await get_peak_hours(time_from, time_to)
    if peaks:
        lines.append("Peak activity hours:")
        for p in peaks[:5]:
            lines.append(f"  - {p['hour']:02d}:00 — {p['count']} events")

    return _truncate("\n".join(lines))


# ---------------------------------------------------------------------------
# Tool: Person Tracker
# ---------------------------------------------------------------------------

async def tool_person_tracker(
    person_name: str | None = None,
    face_id: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
) -> str:
    """Track a person's movements, zone visits, and sightings."""
    lines = ["## Person Tracking"]

    if person_name or face_id:
        # Movement history
        movements = await person_movement_history(
            face_id=face_id, person_name=person_name,
            time_from=time_from, time_to=time_to, limit=MAX_ROWS_PER_TOOL,
        )
        if movements:
            name_display = person_name or face_id or "Unknown"
            lines.append(f"Movement history for {name_display} ({len(movements)} events):")
            for m in movements:
                ts = _fmt_ts(m.get("timestamp"))
                etype = m.get("event_type", "unknown")
                zone = m.get("zone_name", "")
                desc = m.get("description", "")
                zone_str = f" in {zone}" if zone else ""
                lines.append(f"  - [{ts}] {etype}{zone_str}: {desc}")
        else:
            lines.append(f"No movements found for {'name=' + person_name if person_name else 'face_id=' + (face_id or '?')}")

        # Zone visits
        visits = await person_zone_visits(
            face_id=face_id, person_name=person_name,
            time_from=time_from, time_to=time_to,
        )
        if visits:
            lines.append(f"Zones visited:")
            for v in visits:
                lines.append(f"  - {v['zone_name']}: {v['visits']} visits "
                             f"(first: {v['first_visit']}, last: {v['last_visit']})")
    else:
        # General face sightings
        sightings = await face_sightings(time_from=time_from, time_to=time_to, limit=MAX_ROWS_PER_TOOL)
        if sightings:
            lines.append(f"All identified persons ({len(sightings)} people):")
            for s in sightings:
                name = s.get("person_name") or "Unknown"
                fid = s.get("face_id", "?")
                lines.append(f"  - {name} (ID: {fid}): {s['sightings']} sightings, "
                             f"first seen {s['first_seen']}, last seen {s['last_seen']}")
        else:
            lines.append("No identified persons in this period.")

    return _truncate("\n".join(lines))


# ---------------------------------------------------------------------------
# Tool: Zone Monitor
# ---------------------------------------------------------------------------

async def tool_zone_monitor(
    zone_name: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
) -> str:
    """Get zone activity: entries, breaches, loitering, and busiest zones."""
    lines = ["## Zone Activity"]

    # Entry counts
    entries = await zone_entry_counts(time_from, time_to)
    if entries:
        lines.append("Zone entries:")
        for zname, cnt in sorted(entries.items(), key=lambda x: -x[1]):
            lines.append(f"  - {zname}: {cnt} entries")

    # Busiest zones
    busy = await busiest_zones(time_from, time_to, limit=10)
    if busy:
        lines.append("Busiest zones (by total events):")
        for b in busy:
            lines.append(f"  - {b['zone_name']}: {b['event_count']} events")

    # Breaches (filter by zone if specified)
    breaches = await zone_breach_history(
        zone_name=zone_name, time_from=time_from, time_to=time_to, limit=MAX_ROWS_PER_TOOL,
    )
    if breaches:
        lines.append(f"Restricted area breaches ({len(breaches)} found):")
        for b in breaches:
            ts = _fmt_ts(b.get("timestamp"))
            zone = b.get("zone_name", "Unknown")
            person = b.get("person_name") or b.get("face_id") or "Unknown"
            sev = b.get("severity", "?")
            lines.append(f"  - [{ts}] {zone} — {person} (severity {sev})")
    else:
        lines.append("No restricted area breaches found.")

    # Loitering
    loiter = await loitering_stats(time_from, time_to)
    if loiter:
        lines.append("Loitering alerts by zone:")
        for l in loiter:
            lines.append(f"  - {l['zone_name']}: {l['count']} alerts, "
                         f"avg duration {l['avg_seconds']}s")

    return _truncate("\n".join(lines))


# ---------------------------------------------------------------------------
# Tool: Recent Events Search (direct SQL, not vector search)
# ---------------------------------------------------------------------------

async def tool_recent_events(
    event_type: str | None = None,
    zone_name: str | None = None,
    person_name: str | None = None,
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    limit: int = MAX_ROWS_PER_TOOL,
) -> str:
    """Search recent events with exact SQL filters — precise time/type/zone/person matching."""
    factory = get_session_factory()
    async with factory() as session:
        conditions = []
        params = {"limit": limit}

        if event_type:
            conditions.append("e.event_type = :event_type")
            params["event_type"] = event_type
        if zone_name:
            conditions.append("e.zone_name ILIKE :zone_name")
            params["zone_name"] = f"%{zone_name}%"
        if person_name:
            conditions.append("e.person_name ILIKE :person_name")
            params["person_name"] = f"%{person_name}%"
        if time_from:
            conditions.append("e.timestamp >= :t_from")
            params["t_from"] = time_from
        if time_to:
            conditions.append("e.timestamp <= :t_to")
            params["t_to"] = time_to

        where = "WHERE " + " AND ".join(conditions) if conditions else ""

        result = await session.execute(
            text(f"""
                SELECT e.id, e.event_type, e.timestamp, e.camera_id, e.zone_name,
                       e.zone_type, e.face_id, e.person_name, e.posture,
                       e.severity, e.description, e.loitering_seconds,
                       c.name as camera_name
                FROM events e
                LEFT JOIN cameras c ON e.camera_id = c.id
                {where}
                ORDER BY e.timestamp DESC
                LIMIT :limit
            """),
            params,
        )
        rows = [dict(row._mapping) for row in result]

    if not rows:
        return "## Recent Events\nNo events found matching the specified filters."

    lines = [f"## Recent Events ({len(rows)} results)"]
    for r in rows:
        ts = _fmt_ts(r.get("timestamp"))
        etype = r.get("event_type", "unknown")
        cam = r.get("camera_name") or f"camera_{r.get('camera_id', '?')}"
        zone = r.get("zone_name", "")
        person = r.get("person_name") or r.get("face_id") or ""
        sev = r.get("severity", 1)
        desc = r.get("description", "")
        loiter = r.get("loitering_seconds")

        parts = [f"[{ts}] {etype} (sev:{sev}) on {cam}"]
        if zone:
            parts.append(f"zone={zone}")
        if person:
            parts.append(f"person={person}")
        if loiter:
            parts.append(f"loitering={loiter}s")
        if desc:
            parts.append(f"— {desc}")

        lines.append("  - " + " | ".join(parts))

    return _truncate("\n".join(lines))


# ---------------------------------------------------------------------------
# Tool: Occupancy Data
# ---------------------------------------------------------------------------

async def tool_occupancy(
    time_from: datetime | None = None,
    time_to: datetime | None = None,
    camera_name: str | None = None,
) -> str:
    """Get occupancy summaries — people counts and unique tracked persons."""
    factory = get_session_factory()
    async with factory() as session:
        conditions = ["e.event_type = 'occupancy_summary'"]
        params: dict = {"limit": MAX_ROWS_PER_TOOL}

        if time_from:
            conditions.append("e.timestamp >= :t_from")
            params["t_from"] = time_from
        if time_to:
            conditions.append("e.timestamp <= :t_to")
            params["t_to"] = time_to
        if camera_name:
            conditions.append("c.name ILIKE :cam_name")
            params["cam_name"] = f"%{camera_name}%"

        where = "WHERE " + " AND ".join(conditions)

        result = await session.execute(
            text(f"""
                SELECT e.id, e.timestamp, e.description, e.metadata_json,
                       c.name as camera_name
                FROM events e
                LEFT JOIN cameras c ON e.camera_id = c.id
                {where}
                ORDER BY e.timestamp DESC
                LIMIT :limit
            """),
            params,
        )
        rows = [dict(row._mapping) for row in result]

    if not rows:
        return "## Occupancy Data\nNo occupancy summaries found."

    lines = [f"## Occupancy Data ({len(rows)} summaries)"]
    for r in rows:
        ts = _fmt_ts(r.get("timestamp"))
        cam = r.get("camera_name", "Unknown")
        desc = r.get("description", "")
        meta = r.get("metadata_json")

        parts = [f"[{ts}] {cam}: {desc}"]
        if meta and isinstance(meta, dict):
            pc = meta.get("person_count", "?")
            total = meta.get("total_unique_tracks", "?")
            parts.append(f"(in frame: {pc}, total unique: {total})")
            zone_occ = meta.get("zone_occupancy")
            if zone_occ and isinstance(zone_occ, dict):
                for zn, zc in zone_occ.items():
                    parts.append(f"  zone '{zn}': {zc} people")

        lines.append("  - " + " ".join(parts))

    return _truncate("\n".join(lines))


# ---------------------------------------------------------------------------
# Tool registry — all available tools
# ---------------------------------------------------------------------------

ALL_TOOLS = {
    "event_stats": {
        "fn": tool_event_stats,
        "description": "Get event counts by type, severity distribution, and peak hours",
    },
    "person_tracker": {
        "fn": tool_person_tracker,
        "description": "Track a person's movements, zone visits, and sightings",
    },
    "zone_monitor": {
        "fn": tool_zone_monitor,
        "description": "Get zone activity: entries, breaches, loitering, busiest zones",
    },
    "recent_events": {
        "fn": tool_recent_events,
        "description": "Search recent events with exact SQL filters",
    },
    "occupancy": {
        "fn": tool_occupancy,
        "description": "Get occupancy summaries — people counts per camera/zone",
    },
}
