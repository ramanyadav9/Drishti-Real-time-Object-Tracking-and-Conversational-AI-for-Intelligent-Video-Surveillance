"""
Drishti - MJPEG Video Streaming API
Ported from model_best.py:1010-1020.
Serves annotated video frames from running AI processors.
"""

import time

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from app.core.security import get_current_user, User
from app.services.camera_manager import get_processor

router = APIRouter(prefix="/streams", tags=["streams"])


def _mjpeg_generator(camera_id: int):
    """Generate MJPEG frames from a running processor."""
    import cv2

    processor = get_processor(camera_id)
    if not processor:
        return

    while processor.running:
        frame = processor.get_frame()
        if frame is not None:
            ret, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
            if ret:
                yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n"
                    + buffer.tobytes()
                    + b"\r\n"
                )
        else:
            time.sleep(0.01)


@router.get("/{camera_id}/mjpeg")
async def mjpeg_stream(
    camera_id: int,
    current_user: User = Depends(get_current_user),
):
    processor = get_processor(camera_id)
    if not processor or not processor.running:
        raise HTTPException(status_code=404, detail="Camera not running")

    return StreamingResponse(
        _mjpeg_generator(camera_id),
        media_type="multipart/x-mixed-replace; boundary=frame",
    )


@router.get("/{camera_id}/snapshot")
async def get_snapshot(
    camera_id: int,
    current_user: User = Depends(get_current_user),
):
    """Get a single JPEG snapshot from a running camera."""
    import cv2

    processor = get_processor(camera_id)
    if not processor or not processor.running:
        raise HTTPException(status_code=404, detail="Camera not running")

    frame = processor.get_frame()
    if frame is None:
        raise HTTPException(status_code=503, detail="No frame available")

    ret, buffer = cv2.imencode(".jpg", frame)
    if not ret:
        raise HTTPException(status_code=500, detail="Failed to encode frame")

    return StreamingResponse(
        iter([buffer.tobytes()]),
        media_type="image/jpeg",
    )
