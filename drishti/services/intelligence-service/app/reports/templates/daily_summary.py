"""
Drishti Intelligence Service - Daily Summary Report Template
"""

from datetime import datetime, timedelta
from app.analytics.event_stats import count_events_by_type, get_severity_distribution, get_peak_hours
from app.analytics.zone_analytics import busiest_zones, zone_breach_history


async def gather_daily_data(date_from=None, date_to=None) -> str:
    """Gather data for a daily summary report."""
    if not date_from:
        date_from = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    else:
        date_from = datetime.combine(date_from, datetime.min.time())

    if not date_to:
        date_to = datetime.utcnow()
    else:
        date_to = datetime.combine(date_to, datetime.max.time())

    event_counts = await count_events_by_type(date_from, date_to)
    severity_dist = await get_severity_distribution(date_from, date_to)
    peak_hours = await get_peak_hours(date_from, date_to)
    top_zones = await busiest_zones(date_from, date_to, limit=5)
    breaches = await zone_breach_history(time_from=date_from, time_to=date_to, limit=10)

    total = sum(event_counts.values()) if event_counts else 0

    lines = [
        f"Daily Surveillance Summary",
        f"Period: {date_from.strftime('%Y-%m-%d %H:%M')} to {date_to.strftime('%Y-%m-%d %H:%M')}",
        f"",
        f"TOTAL EVENTS: {total}",
        f"",
        "Events by Type:",
    ]
    for etype, count in sorted(event_counts.items(), key=lambda x: -x[1]):
        lines.append(f"  - {etype}: {count}")

    lines.append("")
    lines.append("Severity Distribution:")
    for sev, count in sorted(severity_dist.items()):
        lines.append(f"  - Severity {sev}: {count}")

    if peak_hours:
        lines.append("")
        lines.append("Peak Activity Hours:")
        for ph in peak_hours:
            lines.append(f"  - {ph['hour']:02d}:00 — {ph['count']} events")

    if top_zones:
        lines.append("")
        lines.append("Top Active Zones:")
        for z in top_zones:
            lines.append(f"  - {z['zone_name']}: {z['event_count']} events")

    if breaches:
        lines.append("")
        lines.append(f"Restricted Zone Breaches ({len(breaches)}):")
        for b in breaches:
            ts = b.get("timestamp", "")
            if hasattr(ts, "strftime"):
                ts = ts.strftime("%H:%M:%S")
            lines.append(f"  - [{ts}] Zone: {b.get('zone_name', '?')}, Person: {b.get('person_name') or b.get('face_id') or 'Unknown'}")

    return "\n".join(lines)
