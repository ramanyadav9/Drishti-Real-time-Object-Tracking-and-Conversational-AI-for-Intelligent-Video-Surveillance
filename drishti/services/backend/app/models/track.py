"""
Drishti - Track Model (Pydantic, in-memory only)
Represents the live tracking state for a person in the AI pipeline.
Not stored in the database - lives in memory during processing.
"""

from pydantic import BaseModel, Field
from typing import Optional
import time


class TrackState(BaseModel):
    track_id: int
    face_id: Optional[str] = None
    pose: str = "Unknown"
    face_box: Optional[list[int]] = None
    last_check: float = Field(default_factory=time.time)
    last_detection_log: float = 0.0
    current_zone_ids: set[int] = Field(default_factory=set)

    model_config = {"arbitrary_types_allowed": True}
