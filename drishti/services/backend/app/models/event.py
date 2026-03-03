"""
Drishti - Event Model
Ported from model_best.py _log_event() structure.
"""

from datetime import datetime
from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    event_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    camera_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("cameras.id", ondelete="SET NULL"), nullable=True)
    zone_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("zones.id", ondelete="SET NULL"), nullable=True)
    zone_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    zone_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    face_id: Mapped[str | None] = mapped_column(String(20), nullable=True, index=True)
    person_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    posture: Mapped[str | None] = mapped_column(String(50), nullable=True)
    severity: Mapped[int] = mapped_column(Integer, default=1)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    snapshot_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    loitering_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)
    metadata_json: Mapped[dict | None] = mapped_column(JSON, nullable=True)
