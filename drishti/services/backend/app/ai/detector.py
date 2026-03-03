"""
Drishti - YOLO Object Detector
Ported from model_best.py:586-688 YOLO wrapper.
Wraps Ultralytics YOLOv8 for person detection.
"""

import numpy as np
import torch
from ultralytics import YOLO
import supervision as sv

from app.config import get_settings

settings = get_settings()


class Detector:
    def __init__(self, model_path: str | None = None):
        self.model_path = model_path or settings.yolo_model
        self.using_cuda = torch.cuda.is_available()
        self.model = YOLO(self.model_path)
        if self.using_cuda:
            self.model.to("cuda")

    def detect(self, frame: np.ndarray, classes: list[int] | None = None) -> sv.Detections:
        if classes is None:
            classes = [0]  # person class only
        results = self.model(
            frame,
            verbose=False,
            classes=classes,
            half=self.using_cuda,
        )[0]
        return sv.Detections.from_ultralytics(results)
