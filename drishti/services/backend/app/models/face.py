"""
Drishti - Face Model
Ported from model_best.py FAISS metadata structure.
"""

from datetime import datetime
from sqlalchemy import String, Integer, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Face(Base):
    __tablename__ = "faces"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    face_id: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)  # e.g. "F0001"
    name: Mapped[str] = mapped_column(String(255), nullable=False)  # defaults to face_id
    image_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    embedding_index: Mapped[int | None] = mapped_column(Integer, nullable=True)  # position in FAISS index
    first_seen: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_seen: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_registered: Mapped[bool] = mapped_column(Boolean, default=False)  # manually registered vs auto-enrolled
