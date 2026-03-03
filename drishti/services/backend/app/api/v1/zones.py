"""
Drishti - Zone CRUD API
Ported from model_best.py:1044-1060.
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, require_role, User
from app.models.zone import Zone
from app.services import camera_manager

router = APIRouter(prefix="/zones", tags=["zones"])


class ZoneCreate(BaseModel):
    name: str
    zone_type: str  # 'restricted' or 'loitering'
    points: list[list[float]]  # normalized [[x,y], ...]
    threshold: int = 10
    camera_id: Optional[int] = None


class ZoneUpdate(BaseModel):
    name: Optional[str] = None
    zone_type: Optional[str] = None
    points: Optional[list[list[float]]] = None
    threshold: Optional[int] = None


@router.get("")
async def list_zones(
    camera_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(Zone).order_by(Zone.id)
    if camera_id is not None:
        query = query.where(Zone.camera_id == camera_id)
    result = await db.execute(query)
    zones = result.scalars().all()
    return [
        {
            "id": z.id,
            "name": z.name,
            "zone_type": z.zone_type,
            "points": z.points,
            "threshold": z.threshold,
            "camera_id": z.camera_id,
        }
        for z in zones
    ]


@router.post("", status_code=201)
async def create_zone(
    body: ZoneCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    if len(body.points) < 3:
        raise HTTPException(status_code=400, detail="Zone requires at least 3 points")

    zone = Zone(
        name=body.name,
        zone_type=body.zone_type,
        points=body.points,
        threshold=body.threshold,
        camera_id=body.camera_id,
    )
    db.add(zone)
    await db.flush()
    await db.refresh(zone)

    # Refresh zones in running processor
    if body.camera_id:
        await camera_manager.refresh_zones(body.camera_id)

    return {"id": zone.id, "name": zone.name, "zone_type": zone.zone_type}


@router.put("/{zone_id}")
async def update_zone(
    zone_id: int,
    body: ZoneUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    result = await db.execute(select(Zone).where(Zone.id == zone_id))
    zone = result.scalar_one_or_none()
    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")

    update_data = body.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(zone, key, value)

    await db.flush()

    if zone.camera_id:
        await camera_manager.refresh_zones(zone.camera_id)

    return {"id": zone.id, "name": zone.name}


@router.delete("/{zone_id}")
async def delete_zone(
    zone_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_role("super_admin", "admin")),
):
    result = await db.execute(select(Zone).where(Zone.id == zone_id))
    zone = result.scalar_one_or_none()
    if not zone:
        raise HTTPException(status_code=404, detail="Zone not found")

    cam_id = zone.camera_id
    await db.delete(zone)

    if cam_id:
        await camera_manager.refresh_zones(cam_id)

    return {"success": True}
