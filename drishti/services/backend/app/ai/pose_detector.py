"""
Drishti - Pose Detector
Ported from model_best.py:979-993 MediaPipe pose estimation.
Classifies posture as Standing, Sitting, or Lying.
"""

from typing import Optional

import cv2
import numpy as np
import mediapipe as mp


class PoseDetector:
    def __init__(self):
        self.pose = mp.solutions.pose.Pose(model_complexity=0)
        self._landmark = mp.solutions.pose.PoseLandmark

    def detect_pose(self, crop: np.ndarray) -> Optional[str]:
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
        self.pose.close()
