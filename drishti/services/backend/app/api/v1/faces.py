"""
Drishti - Face Management API
Ported from model_best.py:1023-1042.
"""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, User
from app.models.face import Face
from app.services import camera_manager

router = APIRouter(prefix="/faces", tags=["faces"])


class FaceUpdate(BaseModel):
    name: str


@router.get("")
async def list_faces(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Face).order_by(Face.last_seen.desc()))
    faces = result.scalars().all()
    return [
        {
            "id": f.id,
            "face_id": f.face_id,
            "name": f.name,
            "image_path": f.image_path,
            "first_seen": f.first_seen.isoformat() if f.first_seen else None,
            "last_seen": f.last_seen.isoformat() if f.last_seen else None,
            "is_registered": f.is_registered,
        }
        for f in faces
    ]


@router.get("/{face_id}")
async def get_face(
    face_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Face).where(Face.face_id == face_id))
    face = result.scalar_one_or_none()
    if not face:
        raise HTTPException(status_code=404, detail="Face not found")
    return {
        "id": face.id,
        "face_id": face.face_id,
        "name": face.name,
        "image_path": face.image_path,
        "first_seen": face.first_seen.isoformat() if face.first_seen else None,
        "last_seen": face.last_seen.isoformat() if face.last_seen else None,
        "is_registered": face.is_registered,
    }


@router.put("/{face_id}")
async def update_face_name(
    face_id: str,
    body: FaceUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Face).where(Face.face_id == face_id))
    face = result.scalar_one_or_none()
    if not face:
        raise HTTPException(status_code=404, detail="Face not found")

    face.name = body.name
    face.is_registered = True
    await db.flush()

    # Refresh name cache for all processors
    await camera_manager.refresh_name_cache()

    return {"face_id": face.face_id, "name": face.name}


@router.get("/{face_id}/image")
async def get_face_image(
    face_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Face).where(Face.face_id == face_id))
    face = result.scalar_one_or_none()
    if not face or not face.image_path:
        raise HTTPException(status_code=404, detail="Face image not found")
    return FileResponse(face.image_path, media_type="image/jpeg")
