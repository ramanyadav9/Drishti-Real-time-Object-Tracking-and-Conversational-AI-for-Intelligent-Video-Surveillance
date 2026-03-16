"""
Drishti - Camera Manager
Ported from app6.py:614-792 camera process management.
Manages DrishtiProcessor instances for each active camera.
"""

import asyncio
from typing import Optional

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session_factory
from app.models.camera import Camera
from app.models.zone import Zone
from app.models.face import Face
from app.ai.drishti_processor import DrishtiProcessor
from app.config import get_settings

settings = get_settings()

# In-memory registry of running processors
_processors: dict[int, DrishtiProcessor] = {}


async def _get_zones_for_camera(camera_id: int) -> list[dict]:
    async with async_session_factory() as session:
        result = await session.execute(select(Zone).where(Zone.camera_id == camera_id))
        zones = result.scalars().all()
        return [
            {
                "id": z.id,
                "name": z.name,
                "zone_type": z.zone_type,
                "points": z.points,
                "threshold": z.threshold,
            }
            for z in zones
        ]


async def _get_name_cache() -> dict[str, str]:
    async with async_session_factory() as session:
        result = await session.execute(select(Face))
        faces = result.scalars().all()
        return {f.face_id: f.name for f in faces}


async def _get_registered_face_ids() -> set[str]:
    async with async_session_factory() as session:
        result = await session.execute(select(Face.face_id).where(Face.is_registered == True))
        return {row[0] for row in result.all()}


async def start_camera(camera_id: int) -> bool:
    """Start AI processing for a camera. Returns True if started successfully."""
    if camera_id in _processors and _processors[camera_id].running:
        return True  # already running

    async with async_session_factory() as session:
        result = await session.execute(select(Camera).where(Camera.id == camera_id))
        camera = result.scalar_one_or_none()
        if not camera:
            raise ValueError(f"Camera {camera_id} not found")

        source = camera.rtsp_url
        # Auto-convert integer strings to int (for webcam index)
        if source.isdigit():
            source = int(source)

    zones = await _get_zones_for_camera(camera_id)
    name_cache = await _get_name_cache()
    registered_ids = await _get_registered_face_ids()

    processor = DrishtiProcessor(
        camera_id=camera_id,
        source=source,
        zones=zones,
        name_cache=name_cache,
        registered_face_ids=registered_ids,
    )
    processor.start()
    _processors[camera_id] = processor

    # Update camera status in DB
    async with async_session_factory() as session:
        await session.execute(
            update(Camera).where(Camera.id == camera_id).values(status="running")
        )
        await session.commit()

    return True


async def stop_camera(camera_id: int) -> bool:
    """Stop AI processing for a camera."""
    processor = _processors.pop(camera_id, None)
    if processor:
        processor.stop()

    async with async_session_factory() as session:
        await session.execute(
            update(Camera).where(Camera.id == camera_id).values(status="stopped")
        )
        await session.commit()

    return True


async def restart_camera(camera_id: int) -> bool:
    await stop_camera(camera_id)
    await asyncio.sleep(0.5)
    return await start_camera(camera_id)


def get_processor(camera_id: int) -> Optional[DrishtiProcessor]:
    return _processors.get(camera_id)


def get_all_processors() -> dict[int, DrishtiProcessor]:
    return dict(_processors)


async def refresh_zones(camera_id: int):
    """Reload zones from DB for a running processor."""
    processor = _processors.get(camera_id)
    if processor:
        zones = await _get_zones_for_camera(camera_id)
        processor.update_zones(zones)


async def refresh_name_cache():
    """Reload face name cache and registered IDs for all running processors."""
    cache = await _get_name_cache()
    registered_ids = await _get_registered_face_ids()
    for processor in _processors.values():
        processor.update_name_cache(cache)
        processor.update_registered_ids(registered_ids)


async def get_camera_status(camera_id: int) -> dict:
    """Get status info for a camera."""
    processor = _processors.get(camera_id)
    return {
        "camera_id": camera_id,
        "running": processor is not None and processor.running,
        "has_frame": processor is not None and processor.output_frame is not None,
    }
