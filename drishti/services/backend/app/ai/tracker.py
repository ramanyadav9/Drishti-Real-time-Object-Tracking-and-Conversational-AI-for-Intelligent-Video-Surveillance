"""
Drishti - ByteTrack Tracker
Ported from model_best.py:589,688 ByteTrack wrapper.
Wraps supervision's ByteTrack for multi-object tracking.
"""

import supervision as sv


class Tracker:
    def __init__(
        self,
        track_activation_threshold: float = 0.25,
        lost_track_buffer: int = 60,
    ):
        self.tracker = sv.ByteTrack(
            track_activation_threshold=track_activation_threshold,
            lost_track_buffer=lost_track_buffer,
        )

    def update(self, detections: sv.Detections) -> sv.Detections:
        return self.tracker.update_with_detections(detections)

    def reset(self):
        self.tracker = sv.ByteTrack(
            track_activation_threshold=self.tracker.track_activation_threshold,
            lost_track_buffer=self.tracker.lost_track_buffer,
        )
