"""
Drishti Intelligence Service - Report Generator
Orchestrates data gathering and LLM-based report generation.
"""

import logging
from app.llm.response_generator import generate_report as llm_generate_report
from app.reports.templates.daily_summary import gather_daily_data
from app.reports.templates.incident_report import gather_incident_data
from app.reports.templates.zone_report import gather_zone_data

logger = logging.getLogger(__name__)


async def generate_report(
    report_type: str,
    date_from=None,
    date_to=None,
    zone_name: str | None = None,
    event_id: int | None = None,
) -> dict:
    """Generate a report by type.
    Returns dict with type, title, content, model_used, timing_ms.
    """
    # Gather raw data based on report type
    if report_type == "daily_summary":
        raw_data = await gather_daily_data(date_from, date_to)
        title = "Daily Surveillance Summary"
    elif report_type == "incident_report":
        raw_data = await gather_incident_data(event_id)
        title = f"Incident Report — Event #{event_id}"
    elif report_type == "zone_report":
        raw_data = await gather_zone_data(zone_name, date_from, date_to)
        title = f"Zone Activity Report" + (f" — {zone_name}" if zone_name else "")
    else:
        return {
            "type": report_type,
            "title": "Unknown Report Type",
            "content": f"Report type '{report_type}' is not supported. Available: daily_summary, incident_report, zone_report",
            "model_used": "",
            "timing_ms": 0,
        }

    # Send to LLM for polished report
    try:
        content, model_used, timing_ms = await llm_generate_report(
            report_type=report_type.replace("_", " "),
            report_data=raw_data,
        )
    except Exception as e:
        logger.error(f"LLM report generation failed: {e}")
        # Fall back to raw data
        content = raw_data
        model_used = "none (raw data)"
        timing_ms = 0

    return {
        "type": report_type,
        "title": title,
        "content": content,
        "model_used": model_used,
        "timing_ms": round(timing_ms, 2),
    }
