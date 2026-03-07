"""
Drishti Intelligence Service - Zone Activity Report Template
"""

from datetime import datetime
from app.analytics.zone_analytics import zone_entry_counts, zone_breach_history, loitering_stats, busiest_zones
from app.analytics.person_timeline import face_sightings


async def gather_zone_data(
    zone_name: str | None = None,
    date_from=None,
    date_to=None,
) -> str:
    """Gather data for a zone activity report."""
    if date_from:
        time_from = datetime.combine(date_from, datetime.min.time())
    else:
        time_from = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)

    if date_to:
        time_to = datetime.combine(date_to, datetime.max.time())
    else:
        time_to = datetime.utcnow()

    entries = await zone_entry_counts(time_from, time_to)
    top_zones = await busiest_zones(time_from, time_to)
    breaches = await zone_breach_history(zone_name=zone_name, time_from=time_from, time_to=time_to)
    loitering = await loitering_stats(time_from, time_to)
    sightings = await face_sightings(time_from, time_to, limit=10)

    lines = [
        f"ZONE ACTIVITY REPORT",
        f"Period: {time_from.strftime('%Y-%m-%d %H:%M')} to {time_to.strftime('%Y-%m-%d %H:%M')}",
    ]

    if zone_name:
        lines.append(f"Filtered Zone: {zone_name}")

    lines.append("")
    lines.append("Zone Entry Counts:")
    if entries:
        for zname, count in sorted(entries.items(), key=lambda x: -x[1]):
            if zone_name and zname != zone_name:
                continue
            lines.append(f"  - {zname}: {count} entries")
    else:
        lines.append("  No zone entry data.")

    lines.append("")
    lines.append("Busiest Zones:")
    for z in top_zones:
        lines.append(f"  - {z['zone_name']}: {z['event_count']} total events")

    if breaches:
        lines.append("")
        lines.append(f"Restricted Breaches ({len(breaches)}):")
        for b in breaches:
            ts = b.get("timestamp", "")
            if hasattr(ts, "strftime"):
                ts = ts.strftime("%H:%M:%S")
            lines.append(
                f"  - [{ts}] Zone: {b.get('zone_name', '?')}, "
                f"Person: {b.get('person_name') or b.get('face_id') or 'Unknown'}, "
                f"Severity: {b.get('severity', '?')}"
            )

    if loitering:
        lines.append("")
        lines.append("Loitering Alerts:")
        for l_stat in loitering:
            if zone_name and l_stat["zone_name"] != zone_name:
                continue
            lines.append(
                f"  - {l_stat['zone_name']}: {l_stat['count']} alerts, "
                f"avg {l_stat['avg_seconds']}s"
            )

    if sightings:
        lines.append("")
        lines.append("Persons Seen:")
        for s in sightings:
            name = s.get("person_name") or s.get("face_id", "Unknown")
            lines.append(f"  - {name}: {s['sightings']} sightings")

    return "\n".join(lines)
