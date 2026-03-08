"""
Drishti - Camera CRUD + Start/Stop API
Ported from app6.py:1616-1711.
"""

import logging
import traceback

logger = logging.getLogger(__name__)

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, require_role, User
from app.models.camera import Camera
from app.services import camera_manager

router = APIRouter(prefix="/cameras", tags=["cameras"])


class CameraCreate(BaseModel):
    name: str
    rtsp_url: str
    location: Optional[str] = None
    building: Optional[str] = None
    block: Optional[str] = None
    use_ocr: bool = False
    use_anpr: bool = False


class CameraUpdate(BaseModel):
    name: Optional[str] = None
    rtsp_url: Optional[str] = None
    location: Optional[str] = None
    building: Optional[str] = None
    block: Optional[str] = None
    use_ocr: Optional[bool] = None
    use_anpr: Optional[bool] = None


@router.get("")
async def list_cameras(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Camera).order_by(Camera.id))
    cameras = result.scalars().all()
    return [
        {
            "id": c.id,
            "name": c.name,
            "rtsp_url": c.rtsp_url,
            "location": c.location,
            "building": c.building,
            "block": c.block,
            "status": c.status,
            "model_port": c.model_port,
            "is_active": c.is_active,
        }
        for c in cameras
    ]


@router.post("", status_code=201)
async def create_camera(
    body: CameraCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    cam = Camera(
        name=body.name,
        rtsp_url=body.rtsp_url,
        location=body.location,
        building=body.building,
        block=body.block,
        use_ocr=body.use_ocr,
        use_anpr=body.use_anpr,
    )
    db.add(cam)
    await db.flush()
    await db.refresh(cam)
    return {"id": cam.id, "name": cam.name, "status": cam.status}


@router.get("/{camera_id}")
async def get_camera(
    camera_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Camera).where(Camera.id == camera_id))
    cam = result.scalar_one_or_none()
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")
    status = await camera_manager.get_camera_status(camera_id)
    return {
        "id": cam.id,
        "name": cam.name,
        "rtsp_url": cam.rtsp_url,
        "location": cam.location,
        "building": cam.building,
        "block": cam.block,
        "status": cam.status,
        "model_port": cam.model_port,
        "is_active": cam.is_active,
        "processing": status,
    }


@router.put("/{camera_id}")
async def update_camera(
    camera_id: int,
    body: CameraUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    result = await db.execute(select(Camera).where(Camera.id == camera_id))
    cam = result.scalar_one_or_none()
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")

    update_data = body.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(cam, key, value)

    await db.flush()
    return {"id": cam.id, "name": cam.name, "status": cam.status}


@router.delete("/{camera_id}")
async def delete_camera(
    camera_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    result = await db.execute(select(Camera).where(Camera.id == camera_id))
    cam = result.scalar_one_or_none()
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")

    await camera_manager.stop_camera(camera_id)
    await db.delete(cam)
    return {"success": True}


@router.post("/{camera_id}/start")
async def start_camera(
    camera_id: int,
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    try:
        await camera_manager.start_camera(camera_id)
        return {"success": True, "camera_id": camera_id, "status": "running"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Failed to start camera {camera_id}:\n{traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=f"Failed to start camera: {e}")


@router.post("/{camera_id}/stop")
async def stop_camera(
    camera_id: int,
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    await camera_manager.stop_camera(camera_id)
    return {"success": True, "camera_id": camera_id, "status": "stopped"}


@router.post("/{camera_id}/restart")
async def restart_camera(
    camera_id: int,
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    await camera_manager.restart_camera(camera_id)
    return {"success": True, "camera_id": camera_id, "status": "running"}
