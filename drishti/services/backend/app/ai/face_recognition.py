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
    # Threshold for matching registered faces (lower = more lenient)
    REGISTERED_THRESHOLD = 0.35
    # Threshold below which we still won't auto-enroll if near a registered face
    REGISTERED_BLOCK_THRESHOLD = 0.30

    def __init__(self):
        self.face_app = None
        self.index = None
        self.meta: dict[int, str] = {}
        self.next_id = 1
        self.registered_face_ids: set[str] = set()  # populated from DB via update_registered_ids()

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

    def update_registered_ids(self, registered_ids: set[str]):
        """Update the set of manually registered face IDs (called when name cache refreshes)."""
        self.registered_face_ids = registered_ids

    def process_crop(self, crop: np.ndarray) -> tuple[Optional[str], Optional[np.ndarray]]:
        """
        Process a person crop image. Returns (face_id_or_None, face_bbox_or_None).

        Two-tier threshold system:
        - Registered faces (ground truth): 0.35 threshold (lenient - same person, different angles)
        - Auto-detected faces: settings.similarity_threshold (stricter)
        - Blocks auto-enrollment if face is close to any registered face (>0.30)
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
            similarity = D[0][0]
            matched_face_id = self.meta.get(int(I[0][0]) + 1)

            # Two-tier threshold: lower for registered faces (they are ground truth)
            is_registered = matched_face_id in self.registered_face_ids
            threshold = self.REGISTERED_THRESHOLD if is_registered else settings.similarity_threshold

            if similarity > threshold:
                return matched_face_id, face_box

            # Block auto-enrollment if face is somewhat similar to a registered face
            # This prevents creating F0016 duplicates of registered F0001
            if is_registered and similarity > self.REGISTERED_BLOCK_THRESHOLD:
                logger.debug(
                    f"Face near registered {matched_face_id} (sim={similarity:.3f}) - returning match instead of enrolling"
                )
                return matched_face_id, face_box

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

    def register_face_from_image(self, image: np.ndarray) -> tuple[Optional[str], Optional[np.ndarray], str]:
        """
        Register a new face from an uploaded image.
        Returns (face_id or None, face_crop or None, message).
        """
        if self.face_app is None:
            return None, None, "Face recognition is not available"

        faces = self.face_app.get(image)
        if not faces:
            return None, None, "No face detected in the image. Please upload a clear photo with a visible face."

        # Pick the largest face
        face = sorted(faces, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))[-1]

        if face.det_score < 0.5:
            return None, None, "Face quality is too low. Please upload a clearer photo."

        # Compute normalized embedding
        emb = np.expand_dims(face.embedding, axis=0).astype(np.float32)
        faiss.normalize_L2(emb)

        # Check for duplicates
        if self.index is not None and self.index.ntotal > 0:
            D, I = self.index.search(emb, 1)
            if D[0][0] > 0.6:
                existing_id = self.meta.get(int(I[0][0]) + 1, "unknown")
                return None, None, f"This face is already registered as {existing_id}. Similarity: {D[0][0]:.2f}"

        # Enroll
        new_face_id = f"F{self.next_id:04d}"
        if self.index is not None:
            self.index.add(emb)
            self.meta[self.next_id] = new_face_id
            self.next_id += 1
            self._save_index()

        # Save face crop
        self._save_face_image(new_face_id, face, image)

        # Get the crop for returning
        fx1, fy1, fx2, fy2 = face.bbox.astype(int)
        h, w = image.shape[:2]
        face_crop = image[max(0, fy1):min(h, fy2), max(0, fx1):min(w, fx2)]

        return new_face_id, face_crop, "Face registered successfully"

    def get_face_image_path(self, face_id: str) -> Optional[str]:
        path = os.path.join(settings.faces_dir, f"{face_id}.jpg")
        return path if os.path.exists(path) else None


# Shared singleton for face registration (avoids reloading model per request)
_shared_recognizer: Optional[FaceRecognizer] = None


def get_shared_recognizer() -> FaceRecognizer:
    global _shared_recognizer
    if _shared_recognizer is None:
        _shared_recognizer = FaceRecognizer()
    return _shared_recognizer
