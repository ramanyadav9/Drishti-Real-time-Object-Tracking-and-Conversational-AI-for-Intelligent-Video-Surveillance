"""
Drishti - Health Check Endpoint
"""

from fastapi import APIRouter
from app.services.camera_manager import get_all_processors

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    processors = get_all_processors()
    return {
        "status": "ok",
        "service": "drishti-backend",
        "active_cameras": len([p for p in processors.values() if p.running]),
    }
