"""
Drishti - Zone Model
Ported from model_best.py zone DB schema.
"""

from datetime import datetime
from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Zone(Base):
    __tablename__ = "zones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    zone_type: Mapped[str] = mapped_column(String(50), nullable=False)  # 'restricted' or 'loitering'
    points: Mapped[dict] = mapped_column(JSON, nullable=False)  # [[x,y], ...] normalized coords
    threshold: Mapped[int] = mapped_column(Integer, default=10)  # loitering threshold in seconds
    camera_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("cameras.id", ondelete="CASCADE"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
