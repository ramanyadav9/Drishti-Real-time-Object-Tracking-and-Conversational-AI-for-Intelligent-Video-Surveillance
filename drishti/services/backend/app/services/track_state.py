"""
Drishti - Track State Manager
Ported from model_best.py:691-738 state change tracking.
Manages per-track state: identity, posture, zone membership.
Detects state changes to avoid duplicate event logging.
"""

import time
from typing import Optional
from app.models.track import TrackState


class TrackStateManager:
    def __init__(self):
        self.tracks: dict[int, TrackState] = {}

    def get_or_create(self, track_id: int) -> tuple[TrackState, bool]:
        """Returns (state, is_new). Creates a new track if needed."""
        is_new = track_id not in self.tracks
        if is_new:
            self.tracks[track_id] = TrackState(track_id=track_id)
        return self.tracks[track_id], is_new

    def update_identity(self, track_id: int, face_id: str) -> Optional[str]:
        """
        Update face_id for a track. Returns old face_id if changed, None if unchanged.
        """
        state = self.tracks.get(track_id)
        if not state:
            return None
        if face_id and face_id != state.face_id:
            old = state.face_id
            state.face_id = face_id
            return old  # identity changed
        return None  # no change

    def update_pose(self, track_id: int, pose: str) -> Optional[str]:
        """
        Update posture for a track. Returns old pose if changed, None if unchanged.
        """
        state = self.tracks.get(track_id)
        if not state:
            return None
        if pose and pose != state.pose:
            old = state.pose
            state.pose = pose
            return old  # pose changed
        return None  # no change

    def update_face_box(self, track_id: int, face_box: list[int]):
        state = self.tracks.get(track_id)
        if state and face_box is not None:
            state.face_box = face_box

    def should_log_detection(self, track_id: int, interval: float) -> bool:
        """Check if enough time has passed to log a periodic detection event."""
        state = self.tracks.get(track_id)
        if not state:
            return False
        if time.time() - state.last_detection_log > interval:
            state.last_detection_log = time.time()
            return True
        return False

    def add_zone(self, track_id: int, zone_id: int) -> bool:
        """Returns True if zone was newly entered (not already tracked)."""
        state = self.tracks.get(track_id)
        if not state:
            return False
        if zone_id not in state.current_zone_ids:
            state.current_zone_ids.add(zone_id)
            return True
        return False

    def remove_zone(self, track_id: int, zone_id: int) -> bool:
        """Returns True if zone was actually being tracked."""
        state = self.tracks.get(track_id)
        if not state:
            return False
        if zone_id in state.current_zone_ids:
            state.current_zone_ids.discard(zone_id)
            return True
        return False

    def get_exited_zones(self, track_id: int, current_zones: set[int]) -> set[int]:
        """Returns zone IDs the track was in before but is no longer in."""
        state = self.tracks.get(track_id)
        if not state:
            return set()
        return state.current_zone_ids - current_zones

    def cleanup_lost_tracks(self, active_track_ids: set[int]) -> list[TrackState]:
        """Remove tracks not in active set. Returns removed TrackStates (for exit logging)."""
        lost = []
        for tid in list(self.tracks.keys()):
            if tid not in active_track_ids:
                lost.append(self.tracks.pop(tid))
        return lost

    def get_state(self, track_id: int) -> Optional[TrackState]:
        return self.tracks.get(track_id)

    def all_track_ids(self) -> set[int]:
        return set(self.tracks.keys())
