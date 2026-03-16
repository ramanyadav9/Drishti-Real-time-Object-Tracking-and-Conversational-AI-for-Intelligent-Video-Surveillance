"""
Drishti - Face Management API
Ported from model_best.py:1023-1042.
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import cv2
import numpy as np
from datetime import datetime, timezone

from app.core.database import get_db
from app.core.security import get_current_user, User
from app.models.face import Face
from app.ai.face_recognition import get_shared_recognizer
from app.services import camera_manager

import logging
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/faces", tags=["faces"])


class FaceUpdate(BaseModel):
    name: str


class FaceCreateResponse(BaseModel):
    face_id: str
    name: str
    message: str


@router.post("", response_model=FaceCreateResponse)
async def register_face(
    file: UploadFile = File(...),
    name: str = Form(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Register a new face by uploading a photo."""
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image (JPG, PNG)")

    contents = await file.read()
    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image must be under 5MB")

    # Decode image
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="Could not decode image")

    # Run face detection + registration via shared FaceRecognizer
    try:
        recognizer = get_shared_recognizer()
        face_id, face_crop, message = recognizer.register_face_from_image(image)
    except Exception as e:
        logger.error(f"Face registration error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Face processing failed: {str(e)}")

    if face_id is None:
        raise HTTPException(status_code=400, detail=message)

    # Create DB record
    now = datetime.now(timezone.utc)
    face_record = Face(
        face_id=face_id,
        name=name,
        image_path=recognizer.get_face_image_path(face_id),
        first_seen=now,
        last_seen=now,
        is_registered=True,
    )
    db.add(face_record)
    await db.flush()

    # Refresh name cache so live cameras recognize immediately
    try:
        await camera_manager.refresh_name_cache()
    except Exception:
        pass  # Non-critical, cameras will pick up on next cycle

    return FaceCreateResponse(face_id=face_id, name=name, message=message)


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
