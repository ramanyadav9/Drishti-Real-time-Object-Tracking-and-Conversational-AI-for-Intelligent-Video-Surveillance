"""
Drishti Backend - Reports Proxy Endpoint
Proxies report requests to the intelligence service. Requires JWT auth.
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

from app.core.security import get_current_user, User
from app.services import intelligence_client

router = APIRouter(prefix="/reports", tags=["reports"])


class ReportRequest(BaseModel):
    type: str
    date_from: Optional[date] = None
    date_to: Optional[date] = None
    zone_name: Optional[str] = None
    event_id: Optional[int] = None


@router.post("/generate")
async def generate_report(req: ReportRequest, current_user: User = Depends(get_current_user)):
    try:
        result = await intelligence_client.generate_report(
            report_type=req.type,
            date_from=req.date_from,
            date_to=req.date_to,
            zone_name=req.zone_name,
            event_id=req.event_id,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Intelligence service error: {str(e)}")


@router.get("/types")
async def list_report_types(current_user: User = Depends(get_current_user)):
    try:
        import httpx
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get("http://localhost:8100/reports/types")
            resp.raise_for_status()
            return resp.json()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Intelligence service error: {str(e)}")
