"""
Drishti - Storage Service
Filesystem-based storage for faces, snapshots, and data files.
Replaces OpenSearch + MinIO with simple local filesystem operations.
"""

import os
import shutil
from typing import Optional

from app.config import get_settings

settings = get_settings()


class StorageService:
    def __init__(self):
        self._ensure_dirs()

    def _ensure_dirs(self):
        for d in [settings.data_dir, settings.faces_dir, settings.snapshots_dir, settings.logs_dir]:
            os.makedirs(d, exist_ok=True)

    def save_face_image(self, face_id: str, image_bytes: bytes) -> str:
        path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
        with open(path, "wb") as f:
            f.write(image_bytes)
        return path

    def get_face_image_path(self, face_id: str) -> Optional[str]:
        path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
        return path if os.path.exists(path) else None

    def save_snapshot(self, filename: str, image_bytes: bytes) -> str:
        path = os.path.join(settings.snapshots_dir, filename)
        with open(path, "wb") as f:
            f.write(image_bytes)
        return path

    def get_snapshot_path(self, filename: str) -> Optional[str]:
        path = os.path.join(settings.snapshots_dir, filename)
        return path if os.path.exists(path) else None

    def list_faces(self) -> list[str]:
        if not os.path.isdir(settings.faces_dir):
            return []
        return [
            f for f in os.listdir(settings.faces_dir)
            if f.endswith((".jpg", ".png"))
        ]

    def delete_face_image(self, face_id: str) -> bool:
        path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
        if os.path.exists(path):
            os.remove(path)
            return True
        return False


storage_service = StorageService()
