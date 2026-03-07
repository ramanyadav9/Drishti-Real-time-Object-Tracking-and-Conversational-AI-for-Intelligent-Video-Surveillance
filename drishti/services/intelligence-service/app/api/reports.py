"""
Drishti Intelligence Service - Report Endpoints
"""

from fastapi import APIRouter, HTTPException
from app.models.report import ReportRequest, ReportResponse, REPORT_TYPES
from app.reports.generator import generate_report

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/generate", response_model=ReportResponse)
async def generate_report_endpoint(req: ReportRequest):
    try:
        result = await generate_report(
            report_type=req.type,
            date_from=req.date_from,
            date_to=req.date_to,
            zone_name=req.zone_name,
            event_id=req.event_id,
        )
        return ReportResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Report generation failed: {str(e)}")


@router.get("/types")
async def list_report_types():
    return {"types": REPORT_TYPES}
