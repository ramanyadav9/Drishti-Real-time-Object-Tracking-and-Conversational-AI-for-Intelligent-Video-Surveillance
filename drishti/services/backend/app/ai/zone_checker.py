"""
Drishti - Zone Checker
Ported from model_best.py:749-876 zone intersection logic.
Checks if bounding boxes intersect with defined zones.
"""

import cv2
import numpy as np


class ZoneChecker:
    @staticmethod
    def check_person_in_zone(
        bbox: tuple[int, int, int, int],
        zone_points_px: np.ndarray,
    ) -> bool:
        """
        Check if a person's bounding box intersects a zone polygon.
        Uses 6 sensitive check points on the bbox.

        Args:
            bbox: (x1, y1, x2, y2) pixel coordinates
            zone_points_px: np.ndarray of shape (N, 2), pixel coordinates of zone polygon
        """
        x1, y1, x2, y2 = bbox
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        check_points = [
            (cx, y2),            # bottom center
            (cx, cy),            # center
            (x1, y2),            # bottom left
            (x2, y2),            # bottom right
            (x1, cy),            # mid left
            (x2, cy),            # mid right
        ]

        for pt in check_points:
            if cv2.pointPolygonTest(zone_points_px, pt, False) >= 0:
                return True
        return False

    @staticmethod
    def normalize_to_pixels(
        points: list[list[float]],
        frame_width: int,
        frame_height: int,
    ) -> np.ndarray:
        """Convert normalized [0..1] zone points to pixel coordinates."""
        return np.array(
            [(int(p[0] * frame_width), int(p[1] * frame_height)) for p in points],
            dtype=np.int32,
        )
