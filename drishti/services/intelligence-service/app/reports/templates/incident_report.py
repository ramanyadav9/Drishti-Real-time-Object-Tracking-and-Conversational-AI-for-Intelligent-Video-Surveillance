"""
Drishti Intelligence Service - Incident Report Template
"""

from datetime import datetime, timedelta
from sqlalchemy import text

from app.db import get_session_factory


async def gather_incident_data(event_id: int | None = None) -> str:
    """Gather data for an incident report from a specific event."""
    if not event_id:
        return "No event ID specified for incident report."

    factory = get_session_factory()
    async with factory() as session:
        # Get the incident event
        result = await session.execute(
            text("""
                SELECT e.*, c.name as camera_name, c.location as camera_location, c.building
                FROM events e
                LEFT JOIN cameras c ON e.camera_id = c.id
                WHERE e.id = :event_id
            """),
            {"event_id": event_id},
        )
        row = result.mappings().first()
        if not row:
            return f"Event #{event_id} not found."

        event = dict(row)

        # Get related events (same zone/face within 30 min window)
        ts = event.get("timestamp")
        related_conditions = []
        params = {"event_id": event_id}

        if ts:
            related_conditions.append("timestamp BETWEEN :t_from AND :t_to")
            params["t_from"] = ts - timedelta(minutes=30)
            params["t_to"] = ts + timedelta(minutes=30)

        if event.get("face_id"):
            related_conditions.append("face_id = :face_id")
            params["face_id"] = event["face_id"]
        elif event.get("zone_name"):
            related_conditions.append("zone_name = :zone_name")
            params["zone_name"] = event["zone_name"]

        related_events = []
        if related_conditions:
            where = " AND ".join(related_conditions)
            result = await session.execute(
                text(f"""
                    SELECT id, event_type, timestamp, zone_name, face_id, person_name,
                           severity, description
                    FROM events
                    WHERE id != :event_id AND {where}
                    ORDER BY timestamp
                    LIMIT 20
                """),
                params,
            )
            related_events = [dict(r._mapping) for r in result]

    # Format report data
    ts_str = event.get("timestamp", "")
    if hasattr(ts_str, "strftime"):
        ts_str = ts_str.strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        f"INCIDENT REPORT — Event #{event_id}",
        f"",
        f"Timestamp: {ts_str}",
        f"Event Type: {event.get('event_type', 'Unknown')}",
        f"Severity: {event.get('severity', '?')}/10",
        f"Camera: {event.get('camera_name', 'Unknown')} (Location: {event.get('camera_location', 'N/A')}, Building: {event.get('building', 'N/A')})",
        f"Zone: {event.get('zone_name', 'N/A')} ({event.get('zone_type', '')})",
        f"Person: {event.get('person_name') or event.get('face_id') or 'Unknown'}",
        f"Posture: {event.get('posture', 'N/A')}",
        f"Description: {event.get('description', 'N/A')}",
    ]

    if event.get("loitering_seconds"):
        lines.append(f"Loitering Duration: {event['loitering_seconds']} seconds")

    if related_events:
        lines.append("")
        lines.append(f"RELATED EVENTS ({len(related_events)} within 30-minute window):")
        for re_evt in related_events:
            re_ts = re_evt.get("timestamp", "")
            if hasattr(re_ts, "strftime"):
                re_ts = re_ts.strftime("%H:%M:%S")
            lines.append(
                f"  - [{re_ts}] {re_evt.get('event_type', '?')} | "
                f"Sev: {re_evt.get('severity', '?')} | "
                f"{re_evt.get('description', '')[:100]}"
            )

    return "\n".join(lines)
