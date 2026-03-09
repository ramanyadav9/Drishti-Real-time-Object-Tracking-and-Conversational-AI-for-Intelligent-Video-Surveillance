"""
Drishti Intelligence Service - Report Endpoints
"""

import os
import logging
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.models.report import ReportRequest, ReportResponse, REPORT_TYPES
from app.reports.generator import generate_report
from app.reports.pdf_export import generate_report_pdf, REPORTS_DIR

logger = logging.getLogger(__name__)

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


@router.post("/generate/pdf")
async def generate_report_pdf_endpoint(req: ReportRequest):
    """Generate a report and return it as a downloadable PDF."""
    try:
        result = await generate_report(
            report_type=req.type,
            date_from=req.date_from,
            date_to=req.date_to,
            zone_name=req.zone_name,
            event_id=req.event_id,
        )

        metadata = {}
        if req.date_from:
            metadata["Date From"] = str(req.date_from)
        if req.date_to:
            metadata["Date To"] = str(req.date_to)
        if req.zone_name:
            metadata["Zone"] = req.zone_name
        if req.event_id:
            metadata["Event ID"] = str(req.event_id)

        filepath = generate_report_pdf(
            title=result["title"],
            report_type=result["type"],
            content=result["content"],
            metadata=metadata,
        )

        return FileResponse(
            filepath,
            media_type="application/pdf",
            filename=os.path.basename(filepath),
        )
    except Exception as e:
        logger.error(f"PDF report generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"PDF report generation failed: {str(e)}")


@router.get("/list")
async def list_saved_reports():
    """List all previously generated PDF reports."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    reports = []
    for f in sorted(os.listdir(REPORTS_DIR), reverse=True):
        if f.endswith(".pdf"):
            filepath = os.path.join(REPORTS_DIR, f)
            reports.append({
                "filename": f,
                "size_kb": round(os.path.getsize(filepath) / 1024, 1),
                "created": os.path.getmtime(filepath),
            })
    return {"reports": reports}


@router.get("/download/{filename}")
async def download_report(filename: str):
    """Download a previously generated PDF report."""
    filepath = os.path.join(REPORTS_DIR, filename)
    if not os.path.exists(filepath) or not filename.endswith(".pdf"):
        raise HTTPException(status_code=404, detail="Report not found")
    return FileResponse(filepath, media_type="application/pdf", filename=filename)


@router.get("/types")
async def list_report_types():
    return {"types": REPORT_TYPES}
