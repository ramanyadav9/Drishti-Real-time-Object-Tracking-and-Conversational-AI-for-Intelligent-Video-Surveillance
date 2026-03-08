"""
Drishti - Face Recognition Module
Ported from model_best.py:592-617,946-977 InsightFace + FAISS.
Handles face detection, embedding, matching, and enrollment.
"""

import os
import pickle
from typing import Optional

import logging

import cv2
import numpy as np

from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

# Optional heavy imports – skip if not installed
_HAS_INSIGHTFACE = False
try:
    import faiss
    import torch
    from insightface.app import FaceAnalysis
    _HAS_INSIGHTFACE = True
except Exception:
    logger.warning("insightface/faiss not available – face recognition disabled")


class FaceRecognizer:
    def __init__(self):
        self.face_app = None
        self.index = None
        self.meta: dict[int, str] = {}
        self.next_id = 1

        if not _HAS_INSIGHTFACE:
            logger.warning("FaceRecognizer: running in disabled mode (insightface not available)")
            return

        ctx = 0 if torch.cuda.is_available() else -1
        providers = ["CUDAExecutionProvider", "CPUExecutionProvider"]
        self.face_app = FaceAnalysis(name=settings.face_model, providers=providers)
        self.face_app.prepare(ctx_id=ctx, det_size=(640, 640))

        self.index = faiss.IndexFlatIP(settings.embedding_dim)
        self._load_index()

    def _load_index(self):
        if self.index is None:
            return
        if os.path.exists(settings.faiss_index_file):
            self.index = faiss.read_index(settings.faiss_index_file)
            with open(settings.faiss_meta_file, "rb") as f:
                self.meta = pickle.load(f)
            if self.meta:
                int_keys = [k for k in self.meta if isinstance(k, int)]
                self.next_id = (max(int_keys) if int_keys else 0) + 1

    def _save_index(self):
        if self.index is None:
            return
        os.makedirs(os.path.dirname(settings.faiss_index_file), exist_ok=True)
        faiss.write_index(self.index, settings.faiss_index_file)
        with open(settings.faiss_meta_file, "wb") as f:
            pickle.dump(self.meta, f)

    def process_crop(self, crop: np.ndarray) -> tuple[Optional[str], Optional[np.ndarray]]:
        """
        Process a person crop image. Returns (face_id_or_None, face_bbox_or_None).
        If a new face is enrolled, saves it and returns the new face_id.
        """
        if self.face_app is None:
            return None, None
        faces = self.face_app.get(crop)
        if not faces:
            return None, None

        # Pick the largest face
        face = sorted(faces, key=lambda x: x.bbox[2] * x.bbox[3])[-1]

        # Basic check: face center should be in upper half of crop
        face_center_y = (face.bbox[1] + face.bbox[3]) / 2
        if face_center_y >= crop.shape[0] * 0.45:
            return None, None

        face_box = face.bbox.astype(int)

        # Compute normalized embedding
        emb = np.expand_dims(face.embedding, axis=0).astype(np.float32)
        faiss.normalize_L2(emb)

        # Search index
        if self.index.ntotal > 0:
            D, I = self.index.search(emb, 1)
            if D[0][0] > settings.similarity_threshold:
                face_id = self.meta.get(int(I[0][0]) + 1)
                return face_id, face_box

        # Enroll new face if quality is sufficient
        if face.det_score > settings.face_quality_threshold:
            new_face_id = f"F{self.next_id:04d}"
            self.index.add(emb)
            self.meta[self.next_id] = new_face_id
            self.next_id += 1
            self._save_index()

            # Save face image crop
            self._save_face_image(new_face_id, face, crop)
            return new_face_id, face_box

        return None, face_box

    def _save_face_image(self, face_id: str, face, crop: np.ndarray):
        os.makedirs(settings.faces_dir, exist_ok=True)
        fx1, fy1, fx2, fy2 = face.bbox.astype(int)
        h, w = crop.shape[:2]
        face_img = crop[max(0, fy1):min(h, fy2), max(0, fx1):min(w, fx2)]
        if face_img.size > 0:
            path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
            cv2.imwrite(path, face_img)

    def get_face_image_path(self, face_id: str) -> Optional[str]:
        path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
        return path if os.path.exists(path) else None
