"""
Drishti Intelligence Service - Report Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


class ReportRequest(BaseModel):
    type: str = Field(..., description="Report type: daily_summary, incident_report, zone_report")
    date_from: Optional[date] = None
    date_to: Optional[date] = None
    zone_name: Optional[str] = None
    event_id: Optional[int] = None


class ReportResponse(BaseModel):
    type: str
    title: str
    content: str
    model_used: str = ""
    timing_ms: float = 0.0


REPORT_TYPES = [
    {"type": "daily_summary", "description": "Daily summary of all surveillance events, alerts, and activity"},
    {"type": "incident_report", "description": "Detailed report on a specific incident or event"},
    {"type": "zone_report", "description": "Activity report for a specific zone"},
]
