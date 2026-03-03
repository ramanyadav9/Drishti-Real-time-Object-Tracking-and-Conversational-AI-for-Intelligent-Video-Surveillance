"""
Drishti - Main AI Pipeline Processor
Ported from model_best.py:666-937 (_camera_loop + _async_process).
Orchestrates: Frame Grab -> YOLO Detect -> ByteTrack -> Face/Pose -> Zones -> Events.
Each camera gets its own DrishtiProcessor instance running in a thread.
"""

import os
import asyncio
import threading
import time
from queue import Queue, Empty
from typing import Optional

import cv2
import numpy as np

from app.config import get_settings
from app.ai.detector import Detector
from app.ai.tracker import Tracker
from app.ai.face_recognition import FaceRecognizer
from app.ai.pose_detector import PoseDetector
from app.ai.zone_checker import ZoneChecker
from app.services.track_state import TrackStateManager
from app.services.event_processor import create_event, build_description

settings = get_settings()

SEVERITY = {
    "detection": settings.severity_detection,
    "state_change": settings.severity_state_change,
    "zone_entry": settings.severity_zone_entry,
    "zone_exit": settings.severity_zone_exit,
    "loitering_alert": settings.severity_loitering_alert,
    "restricted_breach": settings.severity_restricted_breach,
}


class FrameGrabber:
    """Threaded frame reader with reconnection. Ported from model_best.py:508-548."""

    def __init__(self, source):
        self.source = source
        self.cap = self._open_capture(source)
        self.stopped = False
        self.queue: Queue = Queue(maxsize=50)

    def _open_capture(self, source) -> cv2.VideoCapture:
        if os.name == "nt" and isinstance(source, int):
            cap = cv2.VideoCapture(source, cv2.CAP_DSHOW)
            if not cap.isOpened():
                cap = cv2.VideoCapture(source)
        else:
            cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            raise ValueError(f"Cannot open video source: {source}")
        return cap

    def start(self):
        threading.Thread(target=self._read_loop, daemon=True).start()
        return self

    def _read_loop(self):
        while not self.stopped:
            ret, frame = self.cap.read()
            if not ret:
                self.cap.release()
                time.sleep(2)
                self.cap = self._open_capture(self.source)
                continue
            if self.queue.full():
                try:
                    self.queue.get_nowait()
                except Empty:
                    pass
            self.queue.put(frame)

    def read(self) -> tuple[bool, Optional[np.ndarray]]:
        try:
            return True, self.queue.get(timeout=1.0)
        except Empty:
            return False, None

    def stop(self):
        self.stopped = True
        self.cap.release()


class AsyncWorker:
    """Background thread for face/pose processing. Ported from model_best.py:550-571."""

    def __init__(self, fn):
        self.input_queue: Queue = Queue()
        self.output_queue: Queue = Queue()
        self.fn = fn
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            try:
                args = self.input_queue.get()
                result = self.fn(args)
                if result:
                    self.output_queue.put(result)
            except Exception:
                pass

    def put(self, item):
        if not self.input_queue.full():
            self.input_queue.put(item)

    def get_results(self) -> list:
        results = []
        while not self.output_queue.empty():
            results.append(self.output_queue.get())
        return results


class DrishtiProcessor:
    """
    Per-camera AI processing pipeline.
    Runs in its own thread. Reads frames, detects, tracks, recognizes faces,
    estimates pose, checks zones, and emits events.
    """

    def __init__(
        self,
        camera_id: int,
        source,
        zones: list[dict] | None = None,
        name_cache: dict[str, str] | None = None,
    ):
        self.camera_id = camera_id
        self.source = source
        self.zones = zones or []
        self.name_cache = name_cache or {}
        self.running = False
        self.output_frame: Optional[np.ndarray] = None
        self.frame_lock = threading.Lock()

        # AI modules (shared across cameras would be more efficient,
        # but per-camera is simpler and matches the original design)
        self.detector = Detector()
        self.tracker = Tracker()
        self.face_recognizer = FaceRecognizer()
        self.pose_detector = PoseDetector()
        self.zone_checker = ZoneChecker()
        self.track_manager = TrackStateManager()

        # Loitering state
        self.loitering_timers: dict[int, dict[int, float]] = {}
        self.loitering_alerted: dict[int, dict[int, bool]] = {}

        # Async worker for face/pose
        self.worker = AsyncWorker(self._async_face_pose)

        # Event loop for async DB writes
        self._loop = asyncio.new_event_loop()
        threading.Thread(target=self._run_event_loop, daemon=True).start()

    def _run_event_loop(self):
        asyncio.set_event_loop(self._loop)
        self._loop.run_forever()

    def _fire_event(self, **kwargs):
        """Schedule an async event creation from a sync context."""
        asyncio.run_coroutine_threadsafe(create_event(**kwargs), self._loop)

    def start(self):
        self.running = True
        threading.Thread(target=self._camera_loop, daemon=True).start()

    def stop(self):
        self.running = False
        self.pose_detector.close()

    def update_zones(self, zones: list[dict]):
        self.zones = zones

    def update_name_cache(self, cache: dict[str, str]):
        self.name_cache = cache

    def get_frame(self) -> Optional[np.ndarray]:
        with self.frame_lock:
            return self.output_frame.copy() if self.output_frame is not None else None

    def _camera_loop(self):
        """Main processing loop. Ported from model_best.py:666-937."""
        try:
            grabber = FrameGrabber(self.source).start()
        except ValueError:
            return

        frame_time = 1.0 / settings.target_fps
        next_frame_time = time.perf_counter()

        while self.running:
            now = time.perf_counter()
            sleep_time = next_frame_time - now
            if sleep_time > 0:
                time.sleep(sleep_time)
            next_frame_time = max(now, next_frame_time + frame_time)

            success, frame = grabber.read()
            if not success:
                time.sleep(0.01)
                continue

            h, w = frame.shape[:2]

            # 1. Detect + Track
            detections = self.detector.detect(frame)
            detections = self.tracker.update(detections)

            # 2. Process async worker results (face/pose)
            for tid, face_id, pose, face_box in self.worker.get_results():
                state = self.track_manager.get_state(tid)
                if not state:
                    continue

                if face_id:
                    old_id = self.track_manager.update_identity(tid, face_id)
                    if old_id is not None:
                        person_name = self.name_cache.get(face_id, face_id)
                        desc = f"Identity resolved: {old_id or f'Track_{tid}'} -> {face_id}"
                        self._fire_event(
                            event_type="state_change",
                            camera_id=self.camera_id,
                            face_id=face_id,
                            person_name=person_name,
                            posture=state.pose,
                            severity=SEVERITY["state_change"],
                            description=desc,
                        )

                if pose:
                    old_pose = self.track_manager.update_pose(tid, pose)
                    if old_pose is not None:
                        pid = state.face_id
                        pname = self.name_cache.get(pid, pid if pid else f"Track_{tid}")
                        desc = f"Posture changed: {old_pose} -> {pose}"
                        self._fire_event(
                            event_type="state_change",
                            camera_id=self.camera_id,
                            face_id=pid,
                            person_name=pname,
                            posture=pose,
                            severity=SEVERITY["state_change"],
                            description=desc,
                        )

                if face_box is not None:
                    self.track_manager.update_face_box(tid, face_box)

            # 3. Initialize new tracks + periodic detection logs
            for tid in detections.tracker_id:
                state, is_new = self.track_manager.get_or_create(tid)
                if is_new:
                    self._fire_event(
                        event_type="detection",
                        camera_id=self.camera_id,
                        person_name=f"Track_{tid}",
                        posture="Unknown",
                        severity=SEVERITY["detection"],
                        description=f"New person detected (Track {tid})",
                    )
                elif self.track_manager.should_log_detection(tid, settings.detection_log_interval_sec):
                    pid = state.face_id
                    pname = self.name_cache.get(pid, pid if pid else f"Track_{tid}")
                    self._fire_event(
                        event_type="detection",
                        camera_id=self.camera_id,
                        face_id=pid,
                        person_name=pname,
                        posture=state.pose,
                        severity=SEVERITY["detection"],
                    )

            # 4. Zone logic
            overlay = frame.copy()
            active_alerts = []
            current_loitering_info: dict[int, int] = {}
            current_zone_occupancy: dict[int, set[int]] = {
                tid: set() for tid in detections.tracker_id
            }

            for zone in self.zones:
                pts = self.zone_checker.normalize_to_pixels(zone["points"], w, h)
                color = (0, 0, 255) if zone["zone_type"] == "restricted" else (0, 165, 255)

                cv2.polylines(frame, [pts], True, color, 2)
                cv2.fillPoly(overlay, [pts], color)

                for tid, bbox in zip(detections.tracker_id, detections.xyxy):
                    state = self.track_manager.get_state(tid)
                    if not state:
                        continue

                    x1, y1, x2, y2 = map(int, bbox)
                    in_zone = self.zone_checker.check_person_in_zone((x1, y1, x2, y2), pts)

                    pid = state.face_id
                    pname = self.name_cache.get(pid, pid if pid else f"Track_{tid}")
                    ppose = state.pose

                    if in_zone:
                        current_zone_occupancy[tid].add(zone["id"])

                        # Zone entry
                        if self.track_manager.add_zone(tid, zone["id"]):
                            self._fire_event(
                                event_type="zone_entry",
                                camera_id=self.camera_id,
                                zone_id=zone["id"],
                                zone_name=zone["name"],
                                zone_type=zone["zone_type"],
                                face_id=pid,
                                person_name=pname,
                                posture=ppose,
                                severity=SEVERITY["zone_entry"],
                                description=build_description("zone_entry", zone_name=zone["name"]),
                            )

                        # Restricted zone
                        if zone["zone_type"] == "restricted":
                            active_alerts.append(f"RESTRICTED: {tid}")
                            cv2.putText(frame, "RESTRICTED", (x1, y1 - 20), 0, 0.8, (0, 0, 255), 2)
                            if not self.loitering_alerted.get(tid, {}).get(zone["id"]):
                                self._fire_event(
                                    event_type="restricted_breach",
                                    camera_id=self.camera_id,
                                    zone_id=zone["id"],
                                    zone_name=zone["name"],
                                    zone_type=zone["zone_type"],
                                    face_id=pid,
                                    person_name=pname,
                                    posture=ppose,
                                    severity=SEVERITY["restricted_breach"],
                                    description=build_description("restricted_breach", zone_name=zone["name"]),
                                )
                                self.loitering_alerted.setdefault(tid, {})[zone["id"]] = True

                        # Loitering zone
                        elif zone["zone_type"] == "loitering":
                            self.loitering_timers.setdefault(tid, {})
                            if zone["id"] not in self.loitering_timers[tid]:
                                self.loitering_timers[tid][zone["id"]] = time.time()
                            elapsed = time.time() - self.loitering_timers[tid][zone["id"]]
                            current_loitering_info[tid] = int(elapsed)
                            if elapsed > zone.get("threshold", 10):
                                active_alerts.append(f"LOITERING: {tid}")
                                cv2.putText(frame, f"LOITERING {int(elapsed)}s", (x1, y1 - 20), 0, 0.6, (0, 165, 255), 2)
                                if not self.loitering_alerted.get(tid, {}).get(zone["id"]):
                                    self._fire_event(
                                        event_type="loitering_alert",
                                        camera_id=self.camera_id,
                                        zone_id=zone["id"],
                                        zone_name=zone["name"],
                                        zone_type=zone["zone_type"],
                                        face_id=pid,
                                        person_name=pname,
                                        posture=ppose,
                                        severity=SEVERITY["loitering_alert"],
                                        loitering_seconds=int(elapsed),
                                        description=build_description("loitering_alert", zone_name=zone["name"], loitering_seconds=int(elapsed)),
                                    )
                                    self.loitering_alerted.setdefault(tid, {})[zone["id"]] = True

            # Zone exit logic
            for tid in list(self.track_manager.all_track_ids()):
                state = self.track_manager.get_state(tid)
                if not state:
                    continue
                exited_zones = self.track_manager.get_exited_zones(tid, current_zone_occupancy.get(tid, set()))
                for zid in exited_zones:
                    zone_data = next((z for z in self.zones if z["id"] == zid), None)
                    if zone_data:
                        pid = state.face_id
                        pname = self.name_cache.get(pid, pid if pid else f"Track_{tid}")
                        self._fire_event(
                            event_type="zone_exit",
                            camera_id=self.camera_id,
                            zone_id=zid,
                            zone_name=zone_data["name"],
                            zone_type=zone_data["zone_type"],
                            face_id=pid,
                            person_name=pname,
                            posture=state.pose,
                            severity=SEVERITY["zone_exit"],
                            description=build_description("zone_exit", zone_name=zone_data["name"]),
                        )
                    self.track_manager.remove_zone(tid, zid)
                    if tid in self.loitering_timers and zid in self.loitering_timers[tid]:
                        del self.loitering_timers[tid][zid]
                    if tid in self.loitering_alerted and zid in self.loitering_alerted[tid]:
                        del self.loitering_alerted[tid][zid]

            # Clean up lost tracks
            active_tids = set(detections.tracker_id)
            lost_tracks = self.track_manager.cleanup_lost_tracks(active_tids)
            for lost in lost_tracks:
                tid = lost.track_id
                if tid in self.loitering_timers:
                    for zid in list(self.loitering_timers[tid].keys()):
                        zone_data = next((z for z in self.zones if z["id"] == zid), None)
                        if zone_data:
                            pid = lost.face_id
                            pname = self.name_cache.get(pid, pid if pid else f"Track_{tid}")
                            self._fire_event(
                                event_type="zone_exit",
                                camera_id=self.camera_id,
                                zone_id=zid,
                                zone_name=zone_data["name"],
                                zone_type=zone_data["zone_type"],
                                face_id=pid,
                                person_name=pname,
                                posture=lost.pose,
                                severity=SEVERITY["zone_exit"],
                            )
                    del self.loitering_timers[tid]
                self.loitering_alerted.pop(tid, None)

            # 5. Draw bounding boxes
            cv2.addWeighted(overlay, 0.2, frame, 0.8, 0, frame)

            draw_queue = []
            for tid, bbox in zip(detections.tracker_id, detections.xyxy):
                state = self.track_manager.get_state(tid)
                if not state:
                    continue
                x1, y1, x2, y2 = map(int, bbox)

                # Send to async worker for face/pose every 0.5s
                if time.time() - state.last_check > 0.5:
                    pad = 15
                    top_pad = 50
                    crop = frame[max(0, y1 - top_pad):min(h, y2 + pad), max(0, x1 - pad):min(w, x2 + pad)]
                    if crop.size > 0:
                        self.worker.put((tid, crop.copy()))
                        state.last_check = time.time()

                pid = state.face_id
                name = "Scanning..."
                if pid:
                    name = self.name_cache.get(pid, pid)

                label = f"{name} [{state.pose}]"
                if tid in current_loitering_info:
                    label += f" {current_loitering_info[tid]}s"

                color = self._gen_color(tid)
                draw_queue.append({"z": y2, "bbox": (x1, y1, x2, y2), "color": color, "label": label})

            draw_queue.sort(key=lambda x: x["z"])

            shapes = frame.copy()
            for obj in draw_queue:
                cv2.rectangle(shapes, (obj["bbox"][0], obj["bbox"][1]), (obj["bbox"][2], obj["bbox"][3]), obj["color"], -1)
            cv2.addWeighted(shapes, 0.25, frame, 0.75, 0, frame)

            for obj in draw_queue:
                x1, y1, x2, y2 = obj["bbox"]
                cv2.rectangle(frame, (x1, y1), (x2, y2), obj["color"], 2)
                (tw, th), _ = cv2.getTextSize(obj["label"], 0, 0.6, 1)
                cv2.rectangle(frame, (x1, y1 - 25), (x1 + tw + 10, y1), obj["color"], -1)
                cv2.putText(frame, obj["label"], (x1 + 5, y1 - 6), 0, 0.6, (255, 255, 255), 2)

            if active_alerts:
                cv2.putText(frame, "ALERT ACTIVE", (50, 50), 0, 1, (0, 0, 255), 2)

            with self.frame_lock:
                self.output_frame = frame

        grabber.stop()

    def _async_face_pose(self, args) -> Optional[tuple]:
        """Process face recognition and pose detection for a crop."""
        tid, crop = args
        face_id = None
        pose = None
        face_box = None

        try:
            face_id, face_box_arr = self.face_recognizer.process_crop(crop)
            if face_box_arr is not None:
                face_box = face_box_arr.tolist() if hasattr(face_box_arr, "tolist") else list(face_box_arr)
        except Exception:
            pass

        try:
            pose = self.pose_detector.detect_pose(crop)
        except Exception:
            pass

        return (tid, face_id, pose, face_box)

    @staticmethod
    def _gen_color(id_num: int) -> tuple[int, int, int]:
        np.random.seed(id_num)
        return tuple(np.random.randint(50, 255, size=3).tolist())
