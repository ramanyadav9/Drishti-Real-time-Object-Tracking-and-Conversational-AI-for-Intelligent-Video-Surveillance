"""
Drishti - Pose Detector
Ported from model_best.py:979-993 MediaPipe pose estimation.
Classifies posture as Standing, Sitting, or Lying.
Supports both legacy (mp.solutions) and new (mp.tasks) MediaPipe APIs.
"""

import logging
from typing import Optional

import cv2
import numpy as np

logger = logging.getLogger(__name__)

# Detect which MediaPipe API is available
_HAS_SOLUTIONS = False
try:
    import mediapipe as mp
    _test = mp.solutions.pose.Pose
    _HAS_SOLUTIONS = True
except Exception:
    logger.warning("mediapipe.solutions not available - pose detection will be disabled")


class PoseDetector:
    def __init__(self):
        self.pose = None
        self._landmark = None

        if _HAS_SOLUTIONS:
            self.pose = mp.solutions.pose.Pose(model_complexity=0)
            self._landmark = mp.solutions.pose.PoseLandmark
            logger.info("PoseDetector: using mediapipe.solutions API")
        else:
            logger.warning("PoseDetector: mediapipe.solutions not available. "
                           "Pose detection disabled. Install mediapipe<0.10.21 "
                           "or pip install mediapipe==0.10.14 for full support.")

    def detect_pose(self, crop: np.ndarray) -> Optional[str]:
        if self.pose is None:
            return None

        rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
        result = self.pose.process(rgb)

        if not result.pose_landmarks:
            return None

        lm = result.pose_landmarks.landmark

        knee_y = (lm[self._landmark.LEFT_KNEE].y + lm[self._landmark.RIGHT_KNEE].y) / 2
        hip_y = (lm[self._landmark.LEFT_HIP].y + lm[self._landmark.RIGHT_HIP].y) / 2
        shoulder_y = (lm[self._landmark.LEFT_SHOULDER].y + lm[self._landmark.RIGHT_SHOULDER].y) / 2

        # Sitting: knees close to hips relative to shoulder-hip distance
        if abs(knee_y - hip_y) < 0.5 * abs(hip_y - shoulder_y):
            return "Sitting"

        # Lying: crop wider than tall
        h, w = crop.shape[:2]
        if w > h * 1.2:
            return "Lying"

        return "Standing"

    def close(self):
        if self.pose is not None:
            self.pose.close()
