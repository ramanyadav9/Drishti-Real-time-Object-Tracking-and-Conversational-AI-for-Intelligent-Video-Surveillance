# Data Processing Pipeline - Netra.AI (नेत्र.AI)

## Overview

This document provides a complete technical guide to the data processing pipeline in Netra.AI, from video capture to OpenSearch storage. It covers the exact data formats generated at each stage, the tracking mechanism, storage optimization strategy, and how everything integrates with the main project.

---

## Table of Contents

1. [Models Required](#1-models-required)
2. [Video Ingestion Architecture](#2-video-ingestion-architecture)
3. [Data Format Evolution](#3-data-format-evolution)
4. [Track-Based Storage Strategy](#4-track-based-storage-strategy)
5. [Complete Processing Pipeline Code](#5-complete-processing-pipeline-code)
6. [Storage Reduction Analysis](#6-storage-reduction-analysis)
7. [Integration with Main Project](#7-integration-with-main-project)

---

## 1. Models Required

### Only 2 Models Needed for MVP

#### Model 1: YOLOv10 (Object Detection)
- **Size**: ~6 MB
- **Purpose**: Real-time object detection from video frames
- **Output**: Bounding boxes, class labels, confidence scores
- **Framework**: Ultralytics YOLO
- **Installation**:
```bash
pip install ultralytics
```

#### Model 2: DeepSORT CNN (Appearance Features)
- **Size**: ~25 MB
- **Purpose**: Extract 128-dimensional appearance features for re-identification
- **Architecture**: ResNet-50 backbone
- **Output**: Feature vectors for track association
- **Installation**:
```bash
pip install deep-sort-realtime
```

### All Other Processing is Algorithmic (No Models)

- **Kalman Filter**: Mathematical algorithm for motion prediction
- **Hungarian Algorithm**: Optimal assignment for detection-to-track matching
- **Correlation Methods**: KNN, PMI, DBSCAN, association rules (all code-based)
- **Behavioral Analysis**: Z-score, EWMA, rule-based anomaly detection
- **Natural Language Descriptions**: Template-based generation

**Total Model Size**: ~31 MB (extremely lightweight)

---

## 2. Video Ingestion Architecture

### Supported Video Sources

#### Option 1: IP Camera via RTSP Stream (Recommended for Production)
```python
import cv2

rtsp_url = "rtsp://username:password@192.168.1.100:554/stream1"
cap = cv2.VideoCapture(rtsp_url)
```

#### Option 2: Phone Camera via IP Webcam App (Development/Testing)
```python
# Install "IP Webcam" app on Android
ip_webcam_url = "http://192.168.1.101:8080/video"
cap = cv2.VideoCapture(ip_webcam_url)
```

#### Option 3: USB Webcam (Local Testing)
```python
cap = cv2.VideoCapture(0)  # 0 = default webcam
```

### Frame Capture Configuration

```python
# Set frame properties
cap.set(cv2.CAP_PROP_FPS, 30)  # 30 frames per second
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

# Configure buffer size (reduce latency)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
```

### Multi-Camera Setup

```python
cameras = {
    "cam_entrance": "rtsp://192.168.1.100:554/stream1",
    "cam_parking": "rtsp://192.168.1.101:554/stream1",
    "cam_corridor": "rtsp://192.168.1.102:554/stream1",
    "cam_exit": "rtsp://192.168.1.103:554/stream1"
}

# Create separate thread for each camera
import threading

def process_camera(camera_id, rtsp_url):
    # Processing loop for this camera
    pass

for cam_id, url in cameras.items():
    thread = threading.Thread(target=process_camera, args=(cam_id, url))
    thread.daemon = True
    thread.start()
```

---

## 3. Data Format Evolution

### Stage 1: Raw YOLO Output (Per Frame)

**When Generated**: Every frame (30 times per second)
**Where**: In-memory only (NOT stored)

```json
{
  "frame_id": 12345,
  "timestamp": 1736512815.234,
  "camera_id": "cam_entrance",
  "resolution": {
    "width": 1920,
    "height": 1080
  },
  "detections": [
    {
      "bbox": {
        "x1": 450,
        "y1": 320,
        "x2": 650,
        "y2": 780
      },
      "class_name": "person",
      "class_id": 0,
      "confidence": 0.9234
    },
    {
      "bbox": {
        "x1": 1200,
        "y1": 500,
        "x2": 1450,
        "y2": 700
      },
      "class_name": "car",
      "class_id": 2,
      "confidence": 0.8876
    }
  ],
  "detection_count": 2
}
```

**Code to Generate**:
```python
from ultralytics import YOLO

model = YOLO('yolov10n.pt')  # Load YOLOv10 nano model

def detect_objects(frame, frame_id, timestamp, camera_id):
    results = model(frame, verbose=False)[0]

    detections = []
    for box in results.boxes:
        det = {
            "bbox": {
                "x1": int(box.xyxy[0][0]),
                "y1": int(box.xyxy[0][1]),
                "x2": int(box.xyxy[0][2]),
                "y2": int(box.xyxy[0][3])
            },
            "class_name": results.names[int(box.cls[0])],
            "class_id": int(box.cls[0]),
            "confidence": float(box.conf[0])
        }
        detections.append(det)

    return {
        "frame_id": frame_id,
        "timestamp": timestamp,
        "camera_id": camera_id,
        "resolution": {"width": frame.shape[1], "height": frame.shape[0]},
        "detections": detections,
        "detection_count": len(detections)
    }
```

---

### Stage 2: After DeepSORT Tracking (Per Frame)

**When Generated**: Every frame (30 times per second)
**Where**: In-memory track state dictionary (NOT stored directly)

```json
{
  "frame_id": 12345,
  "timestamp": 1736512815.234,
  "camera_id": "cam_entrance",
  "tracked_objects": [
    {
      "track_id": 42,
      "class_name": "person",
      "bbox": {
        "x1": 450,
        "y1": 320,
        "x2": 650,
        "y2": 780
      },
      "confidence": 0.9234,
      "track_age": 87,
      "time_since_update": 0,
      "track_state": "confirmed",
      "motion": {
        "velocity_x": 1.2,
        "velocity_y": -0.3,
        "speed": 1.24,
        "direction": "northwest"
      },
      "appearance_features": [0.123, -0.456, 0.789, ...],
      "path_history": [
        {"x": 445, "y": 325, "t": 1736512812.334},
        {"x": 447, "y": 323, "t": 1736512812.634},
        {"x": 450, "y": 320, "t": 1736512815.234}
      ]
    },
    {
      "track_id": 108,
      "class_name": "car",
      "bbox": {
        "x1": 1200,
        "y1": 500,
        "x2": 1450,
        "y2": 700
      },
      "confidence": 0.8876,
      "track_age": 245,
      "time_since_update": 0,
      "track_state": "confirmed",
      "motion": {
        "velocity_x": 0.0,
        "velocity_y": 0.0,
        "speed": 0.0,
        "direction": "stationary"
      },
      "appearance_features": [-0.234, 0.567, -0.890, ...],
      "path_history": [...]
    }
  ]
}
```

**Code to Generate**:
```python
from deep_sort_realtime.deepsort_tracker import DeepSort

tracker = DeepSort(max_age=30, n_init=3, max_iou_distance=0.7)

def track_objects(yolo_detections, frame):
    # Convert YOLO format to DeepSORT format
    detections = []
    for det in yolo_detections['detections']:
        bbox = det['bbox']
        detections.append((
            [bbox['x1'], bbox['y1'], bbox['x2'] - bbox['x1'], bbox['y2'] - bbox['y1']],
            det['confidence'],
            det['class_name']
        ))

    # Update tracker
    tracks = tracker.update_tracks(detections, frame=frame)

    tracked_objects = []
    for track in tracks:
        if not track.is_confirmed():
            continue

        ltrb = track.to_ltrb()
        obj = {
            "track_id": track.track_id,
            "class_name": track.get_det_class(),
            "bbox": {
                "x1": int(ltrb[0]),
                "y1": int(ltrb[1]),
                "x2": int(ltrb[2]),
                "y2": int(ltrb[3])
            },
            "confidence": track.get_det_conf(),
            "track_age": track.age,
            "time_since_update": track.time_since_update,
            "track_state": "confirmed",
            "motion": calculate_motion(track),
            "appearance_features": track.get_feature().tolist()
        }
        tracked_objects.append(obj)

    return tracked_objects
```

---

### Stage 3: Track Event Storage (Selective - Written to OpenSearch)

**When Generated**: Only on storage triggers (NOT every frame)
**Where**: OpenSearch index `netra-tracks-{YYYY.MM.DD}`

#### Event Type 1: Track Entry (When New Track Confirmed)

```json
{
  "event_id": "evt_20260110_150015_cam_entrance_042",
  "event_type": "track_entry",
  "track_id": 42,
  "class": "person",
  "timestamp": "2026-01-10T15:00:15.234Z",
  "camera": {
    "id": "cam_entrance",
    "name": "Main Entrance Camera",
    "zone": "entrance_zone",
    "location": {
      "lat": 28.7041,
      "lon": 77.1025
    }
  },
  "entry_position": {
    "bbox": {"x1": 450, "y1": 320, "x2": 650, "y2": 780},
    "center": {"x": 550, "y": 550}
  },
  "confidence": 0.9234,
  "motion": {
    "speed_mps": 0.62,
    "direction": "northwest",
    "velocity": {"x": 1.2, "y": -0.3}
  },
  "appearance_vector": [0.123, -0.456, ...],
  "metadata": {
    "track_age": 3,
    "first_detected": "2026-01-10T15:00:14.134Z"
  }
}
```

#### Event Type 2: Track Snapshot (Every 10 Seconds for Active Tracks)

```json
{
  "event_id": "evt_20260110_150025_cam_entrance_042",
  "event_type": "track_snapshot",
  "track_id": 42,
  "class": "person",
  "timestamp": "2026-01-10T15:00:25.234Z",
  "camera": {
    "id": "cam_entrance",
    "zone": "entrance_zone"
  },
  "current_position": {
    "bbox": {"x1": 780, "y1": 280, "x2": 980, "y2": 740},
    "center": {"x": 880, "y": 510}
  },
  "motion": {
    "speed_mps": 0.89,
    "direction": "northwest",
    "distance_traveled_m": 8.9
  },
  "duration_seconds": 10,
  "metadata": {
    "track_age": 300,
    "path_length_pixels": 450
  }
}
```

#### Event Type 3: Track Exit (When Track Lost for >30 Frames)

```json
{
  "event_id": "evt_20260110_150045_cam_entrance_042",
  "event_type": "track_exit",
  "track_id": 42,
  "class": "person",
  "timestamp": "2026-01-10T15:00:45.234Z",
  "camera": {
    "id": "cam_entrance",
    "zone": "entrance_zone"
  },
  "exit_position": {
    "bbox": {"x1": 1650, "y1": 120, "x2": 1850, "y2": 580},
    "center": {"x": 1750, "y": 350}
  },
  "summary": {
    "total_duration_seconds": 30,
    "distance_traveled_m": 26.7,
    "avg_speed_mps": 0.89,
    "path_points": 900,
    "snapshots_recorded": 3
  },
  "metadata": {
    "track_age": 900,
    "reason": "left_frame"
  }
}
```

#### Event Type 4: Anomaly Event (When Unusual Behavior Detected)

```json
{
  "event_id": "evt_20260110_150030_cam_parking_108",
  "event_type": "anomaly",
  "anomaly_type": "stationary_vehicle_extended",
  "track_id": 108,
  "class": "car",
  "timestamp": "2026-01-10T15:00:30.234Z",
  "camera": {
    "id": "cam_parking",
    "zone": "parking_lot_A"
  },
  "position": {
    "bbox": {"x1": 1200, "y1": 500, "x2": 1450, "y2": 700},
    "center": {"x": 1325, "y": 600}
  },
  "anomaly_details": {
    "description": "Vehicle stationary for extended period",
    "severity": "medium",
    "threshold_exceeded": "stationary_duration > 7200s",
    "actual_value": 7245.5,
    "z_score": 2.89
  },
  "motion": {
    "speed_mps": 0.0,
    "stationary_duration_seconds": 7245.5
  }
}
```

---

### Stage 4: Enriched Data for LLM Context (Generated by MCP on Query)

**When Generated**: On-demand when user asks questions
**Where**: Returned to LLM via MCP tools

```json
{
  "query_timestamp": "2026-01-10T15:05:00.000Z",
  "query_summary": {
    "total_tracks": 47,
    "unique_objects": {
      "person": 32,
      "car": 12,
      "bicycle": 3
    },
    "cameras_active": ["cam_entrance", "cam_parking", "cam_corridor", "cam_exit"],
    "time_range": {
      "from": "2026-01-10T14:00:00.000Z",
      "to": "2026-01-10T15:00:00.000Z"
    }
  },
  "events": [
    {
      "event_id": "evt_20260110_150045_cam_entrance_042",
      "natural_description": "A person entered through the main entrance at 3:00 PM, walked northwest for 30 seconds covering 26.7 meters, and exited the frame.",
      "temporal_context": "5 minutes ago",
      "correlations": {
        "nearby_events": [
          {
            "track_id": 43,
            "relationship": "entered 2 seconds later",
            "proximity": "3.2 meters behind"
          }
        ],
        "spatial_zone": "entrance_zone",
        "behavioral_pattern": "normal_pedestrian_flow"
      }
    }
  ],
  "aggregations": {
    "peak_activity_time": "2026-01-10T14:30:00.000Z",
    "busiest_camera": "cam_entrance",
    "anomalies_detected": 2
  }
}
```

---

## 4. Track-Based Storage Strategy

### The Scalability Problem

#### Frame-by-Frame Storage (BAD ❌)

**Scenario**: 4 cameras, 30 FPS, average 7 objects per frame

```
Calculations:
- Detections per second per camera: 30 FPS × 7 objects = 210 detections/s
- Detections per hour per camera: 210 × 3600 = 756,000 detections
- Total per hour (4 cameras): 756,000 × 4 = 3,024,000 detections

Storage per detection: ~3 KB (JSON with bbox, features, metadata)
Storage per day: 3 KB × 3,024,000 × 24 = 217.7 GB/day

Monthly storage: 217.7 GB × 30 = 6.53 TB/month
```

**Result**: Completely impractical ❌

---

### Track-Based Storage (GOOD ✅)

#### Storage Triggers (Only Write on These Events)

1. **Track Entry**: When a new track is confirmed (after 3 consecutive frames)
2. **Track Exit**: When track is lost for >30 frames (1 second at 30 FPS)
3. **Periodic Snapshot**: Every 10 seconds for long-duration tracks
4. **Anomaly Detected**: Unusual behavior (stopped, loitering, wrong direction, etc.)

#### Storage Calculation

```
Scenario: Same 4 cameras, 30 FPS, 7 objects per frame

Average track duration: 10 seconds (person walking through frame)
Tracks per hour per camera:
  - Total detection-seconds: 7 objects × 3600s = 25,200
  - Tracks: 25,200 / 10s = 2,520 tracks/hour

Events per track:
  - 1 entry event
  - 1 exit event
  - 1 snapshot (10s duration = 1 snapshot)
  - 0.1 anomaly events (10% of tracks have anomalies)
  - Total: 3.1 events per track

Total events per hour per camera: 2,520 × 3.1 = 7,812 events
Total events per hour (4 cameras): 7,812 × 4 = 31,248 events

Storage per event: ~1.5 KB (compressed JSON)
Storage per day: 1.5 KB × 31,248 × 24 = 1.1 GB/day

Monthly storage: 1.1 GB × 30 = 33 GB/month
```

**Reduction**: 6.53 TB → 33 GB = **99.5% reduction** ✅

---

### In-Memory Track Management

```python
from collections import deque
import time

# Global in-memory track storage
active_tracks = {}

class TrackState:
    """In-memory representation of an active track"""

    def __init__(self, track_id, class_name, timestamp, camera_id):
        self.track_id = track_id
        self.class_name = class_name
        self.camera_id = camera_id

        # Lifecycle timestamps
        self.first_seen = timestamp
        self.last_seen = timestamp
        self.last_snapshot = timestamp

        # Position history (keep last 30 positions = 1 second at 30 FPS)
        self.positions = deque(maxlen=30)

        # Motion tracking
        self.total_distance = 0.0
        self.speeds = deque(maxlen=10)

        # Storage flags
        self.entry_written = False
        self.exit_written = False
        self.snapshot_count = 0

        # Anomaly tracking
        self.stationary_frames = 0
        self.anomaly_detected = False

    def update(self, bbox, motion, timestamp):
        """Update track state with new detection"""
        self.last_seen = timestamp
        self.positions.append({
            "bbox": bbox,
            "timestamp": timestamp,
            "center": self.calculate_center(bbox)
        })

        if motion['speed'] > 0:
            self.speeds.append(motion['speed'])
            self.stationary_frames = 0
        else:
            self.stationary_frames += 1

    def calculate_center(self, bbox):
        return {
            "x": (bbox['x1'] + bbox['x2']) / 2,
            "y": (bbox['y1'] + bbox['y2']) / 2
        }

    def should_snapshot(self, current_time):
        """Check if it's time for periodic snapshot"""
        return (current_time - self.last_snapshot) >= 10.0

    def is_anomalous(self):
        """Check for anomalous behavior"""
        # Example: stationary for >5 seconds (150 frames at 30 FPS)
        if self.stationary_frames > 150:
            return True
        return False
```

---

## 5. Complete Processing Pipeline Code

### Main Processing Loop

```python
import cv2
import time
from collections import defaultdict
from opensearchpy import OpenSearch
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# Initialize models
yolo_model = YOLO('yolov10n.pt')
tracker = DeepSort(max_age=30, n_init=3)

# Initialize OpenSearch client
opensearch_client = OpenSearch(
    hosts=[{'host': 'localhost', 'port': 9200}],
    http_auth=('admin', 'admin'),
    use_ssl=True,
    verify_certs=False
)

# Global track storage (per camera)
camera_tracks = defaultdict(dict)


def process_frame(frame, frame_id, timestamp, camera_id):
    """
    Process single frame through YOLO + DeepSORT
    This runs 30 times per second - ALL IN MEMORY
    """

    # Step 1: YOLO Detection
    yolo_results = yolo_model(frame, verbose=False)[0]

    # Convert to detection format
    detections = []
    for box in yolo_results.boxes:
        detections.append((
            [int(box.xyxy[0][0]), int(box.xyxy[0][1]),
             int(box.xyxy[0][2] - box.xyxy[0][0]),
             int(box.xyxy[0][3] - box.xyxy[0][1])],
            float(box.conf[0]),
            yolo_results.names[int(box.cls[0])]
        ))

    # Step 2: DeepSORT Tracking
    tracks = tracker.update_tracks(detections, frame=frame)

    # Step 3: Update in-memory track states
    current_track_ids = set()

    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        current_track_ids.add(track_id)

        ltrb = track.to_ltrb()
        bbox = {
            "x1": int(ltrb[0]), "y1": int(ltrb[1]),
            "x2": int(ltrb[2]), "y2": int(ltrb[3])
        }

        motion = {
            "speed": calculate_speed(track),
            "direction": calculate_direction(track)
        }

        # Create or update track state
        if track_id not in camera_tracks[camera_id]:
            # NEW TRACK - Initialize state
            camera_tracks[camera_id][track_id] = TrackState(
                track_id=track_id,
                class_name=track.get_det_class(),
                timestamp=timestamp,
                camera_id=camera_id
            )
        else:
            # EXISTING TRACK - Update state
            camera_tracks[camera_id][track_id].update(bbox, motion, timestamp)

    # Step 4: Mark tracks that disappeared
    for track_id in list(camera_tracks[camera_id].keys()):
        if track_id not in current_track_ids:
            track_state = camera_tracks[camera_id][track_id]
            track_state.time_since_update = timestamp - track_state.last_seen


def check_storage_triggers(camera_id, current_time):
    """
    Check all active tracks for storage triggers
    This runs 1 time per second (NOT every frame)
    """

    tracks_to_remove = []

    for track_id, track_state in camera_tracks[camera_id].items():

        # TRIGGER 1: Entry Event (new track confirmed)
        if not track_state.entry_written:
            write_entry_event(track_state)
            track_state.entry_written = True

        # TRIGGER 2: Exit Event (track lost for >1 second)
        time_since_seen = current_time - track_state.last_seen
        if time_since_seen > 1.0 and not track_state.exit_written:
            write_exit_event(track_state, current_time)
            track_state.exit_written = True
            tracks_to_remove.append(track_id)

        # TRIGGER 3: Periodic Snapshot (every 10 seconds)
        if track_state.should_snapshot(current_time):
            write_snapshot_event(track_state, current_time)
            track_state.last_snapshot = current_time
            track_state.snapshot_count += 1

        # TRIGGER 4: Anomaly Event
        if track_state.is_anomalous() and not track_state.anomaly_detected:
            write_anomaly_event(track_state, current_time)
            track_state.anomaly_detected = True

    # Remove completed tracks
    for track_id in tracks_to_remove:
        del camera_tracks[camera_id][track_id]


def write_entry_event(track_state):
    """Write track entry event to OpenSearch"""
    event = {
        "event_id": f"evt_{track_state.camera_id}_{track_state.track_id}_entry",
        "event_type": "track_entry",
        "track_id": track_state.track_id,
        "class": track_state.class_name,
        "timestamp": track_state.first_seen,
        "camera": {
            "id": track_state.camera_id
        },
        "entry_position": track_state.positions[0] if track_state.positions else None
    }

    opensearch_client.index(
        index=f"netra-tracks-{time.strftime('%Y.%m.%d')}",
        body=event
    )
    print(f"✓ Stored ENTRY event: Track {track_state.track_id}")


def write_exit_event(track_state, current_time):
    """Write track exit event to OpenSearch"""
    duration = current_time - track_state.first_seen

    event = {
        "event_id": f"evt_{track_state.camera_id}_{track_state.track_id}_exit",
        "event_type": "track_exit",
        "track_id": track_state.track_id,
        "class": track_state.class_name,
        "timestamp": current_time,
        "camera": {
            "id": track_state.camera_id
        },
        "exit_position": track_state.positions[-1] if track_state.positions else None,
        "summary": {
            "total_duration_seconds": duration,
            "distance_traveled_m": track_state.total_distance,
            "avg_speed_mps": sum(track_state.speeds) / len(track_state.speeds) if track_state.speeds else 0,
            "snapshots_recorded": track_state.snapshot_count
        }
    }

    opensearch_client.index(
        index=f"netra-tracks-{time.strftime('%Y.%m.%d')}",
        body=event
    )
    print(f"✓ Stored EXIT event: Track {track_state.track_id}")


def write_snapshot_event(track_state, current_time):
    """Write periodic snapshot event to OpenSearch"""
    event = {
        "event_id": f"evt_{track_state.camera_id}_{track_state.track_id}_snap_{track_state.snapshot_count}",
        "event_type": "track_snapshot",
        "track_id": track_state.track_id,
        "class": track_state.class_name,
        "timestamp": current_time,
        "camera": {
            "id": track_state.camera_id
        },
        "current_position": track_state.positions[-1] if track_state.positions else None,
        "duration_seconds": current_time - track_state.first_seen
    }

    opensearch_client.index(
        index=f"netra-tracks-{time.strftime('%Y.%m.%d')}",
        body=event
    )
    print(f"✓ Stored SNAPSHOT event: Track {track_state.track_id}")


def write_anomaly_event(track_state, current_time):
    """Write anomaly event to OpenSearch"""
    event = {
        "event_id": f"evt_{track_state.camera_id}_{track_state.track_id}_anomaly",
        "event_type": "anomaly",
        "anomaly_type": "stationary_extended",
        "track_id": track_state.track_id,
        "class": track_state.class_name,
        "timestamp": current_time,
        "camera": {
            "id": track_state.camera_id
        },
        "anomaly_details": {
            "description": f"{track_state.class_name} stationary for extended period",
            "severity": "medium",
            "stationary_frames": track_state.stationary_frames
        }
    }

    opensearch_client.index(
        index=f"netra-tracks-{time.strftime('%Y.%m.%d')}",
        body=event
    )
    print(f"✓ Stored ANOMALY event: Track {track_state.track_id}")


def main_processing_loop(camera_id, rtsp_url):
    """
    Main loop for processing one camera feed
    Run this in separate thread for each camera
    """

    print(f"Starting processing for {camera_id}: {rtsp_url}")

    cap = cv2.VideoCapture(rtsp_url)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce latency

    frame_count = 0
    last_storage_check = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            print(f"Failed to read frame from {camera_id}")
            time.sleep(1)
            continue

        timestamp = time.time()
        frame_count += 1

        # STEP 1: Process frame (runs 30 FPS - in memory)
        process_frame(frame, frame_count, timestamp, camera_id)

        # STEP 2: Check storage triggers (runs 1 Hz - writes to OpenSearch)
        if (timestamp - last_storage_check) >= 1.0:
            check_storage_triggers(camera_id, timestamp)
            last_storage_check = timestamp

        # Optional: Display FPS
        if frame_count % 30 == 0:
            print(f"{camera_id}: Processed {frame_count} frames, Active tracks: {len(camera_tracks[camera_id])}")

    cap.release()


# Helper functions
def calculate_speed(track):
    """Calculate instantaneous speed from track motion"""
    # Implement using Kalman filter velocity
    return 0.0  # Placeholder

def calculate_direction(track):
    """Calculate movement direction"""
    # Implement using velocity components
    return "unknown"  # Placeholder
```

---

### Running Multiple Cameras

```python
import threading

def start_surveillance_system():
    """Start processing all cameras"""

    cameras = {
        "cam_entrance": "rtsp://192.168.1.100:554/stream1",
        "cam_parking": "rtsp://192.168.1.101:554/stream1",
        "cam_corridor": "rtsp://192.168.1.102:554/stream1",
        "cam_exit": "rtsp://192.168.1.103:554/stream1"
    }

    threads = []

    for camera_id, rtsp_url in cameras.items():
        thread = threading.Thread(
            target=main_processing_loop,
            args=(camera_id, rtsp_url),
            daemon=True
        )
        thread.start()
        threads.append(thread)
        print(f"✓ Started thread for {camera_id}")

    # Keep main thread alive
    try:
        for thread in threads:
            thread.join()
    except KeyboardInterrupt:
        print("\nShutting down surveillance system...")


if __name__ == "__main__":
    start_surveillance_system()
```

---

## 6. Storage Reduction Analysis

### Before vs After Comparison

| Metric | Frame-by-Frame | Track-Based | Reduction |
|--------|----------------|-------------|-----------|
| **Events per hour** | 3,024,000 | 31,248 | 99.0% |
| **Storage per day** | 217.7 GB | 1.1 GB | 99.5% |
| **Storage per month** | 6.53 TB | 33 GB | 99.5% |
| **Query performance** | Poor (millions of docs) | Fast (thousands of events) | 100x faster |
| **LLM context** | Overwhelmed | Manageable | ✅ Works |

### Why Track-Based Storage Works

1. **Semantic Events**: LLM understands "person entered" better than 900 individual frame detections
2. **Reduced Redundancy**: No need to store "person at position X" 30 times per second
3. **Query Efficiency**: Asking "who entered at 3 PM?" scans 10 events, not 108,000 frames
4. **Storage Cost**: $1/GB/month on AWS → $33/month vs $6,530/month (198x cheaper)
5. **LLM Token Limits**: Can fit 1 hour of activity in context window (impossible with frame-level data)

---

## 7. Integration with Main Project

### Architecture Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    PHASE 1: VIDEO CAPTURE                   │
│  Camera → OpenCV → Frame Buffer (in-memory)                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                   PHASE 2: AI PROCESSING                    │
│  Frame → YOLOv10 → Detections (in-memory)                  │
│         ↓                                                    │
│  Detections → DeepSORT → Tracked Objects (in-memory)       │
│         ↓                                                    │
│  Update active_tracks dictionary (in-memory)                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                  PHASE 3: SELECTIVE STORAGE                 │
│  Check triggers every 1 second:                             │
│    - New track? → Write entry event                         │
│    - Lost track? → Write exit event                         │
│    - 10s elapsed? → Write snapshot                          │
│    - Anomaly? → Write anomaly event                         │
│         ↓                                                    │
│  Write to OpenSearch (only triggered events)                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                     OPENSEARCH STORAGE                      │
│  Index: netra-tracks-{YYYY.MM.DD}                          │
│  Contains: Entry, Exit, Snapshot, Anomaly events            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    PHASE 4: QUERY TIME                      │
│  User asks: "Who entered at 3 PM?"                          │
│         ↓                                                    │
│  LLM → MCP Tool (fetch_surveillance_events)                 │
│         ↓                                                    │
│  OpenSearch query: event_type=track_entry AND timestamp=... │
│         ↓                                                    │
│  Correlation engine (temporal, spatial, behavioral)         │
│         ↓                                                    │
│  Enriched data → LLM → Natural language response           │
└─────────────────────────────────────────────────────────────┘
```

### MCP Tool Example (Query Time)

```python
# Backend MCP tool that LLM calls
@mcp.tool()
async def fetch_surveillance_events(
    query_type: str,
    time_range: dict,
    camera_id: str = None,
    object_class: str = None
):
    """
    Fetch surveillance events from OpenSearch
    Called by LLM during query processing
    """

    # Build OpenSearch query
    must_conditions = [
        {"range": {"timestamp": {
            "gte": time_range['from'],
            "lte": time_range['to']
        }}}
    ]

    if camera_id:
        must_conditions.append({"term": {"camera.id": camera_id}})

    if object_class:
        must_conditions.append({"term": {"class": object_class}})

    # Execute search
    response = opensearch_client.search(
        index="netra-tracks-*",
        body={
            "query": {
                "bool": {"must": must_conditions}
            },
            "size": 1000,
            "sort": [{"timestamp": "asc"}]
        }
    )

    events = [hit['_source'] for hit in response['hits']['hits']]

    # Apply correlation if requested
    if query_type == "temporal_correlation":
        events = apply_temporal_correlation(events)
    elif query_type == "spatial_correlation":
        events = apply_spatial_correlation(events)

    # Generate natural descriptions
    for event in events:
        event['natural_description'] = generate_description(event)

    return {
        "total_events": len(events),
        "events": events,
        "aggregations": calculate_aggregations(events)
    }
```

### Example Query Flow

**User**: "Show me everyone who entered the building between 2 PM and 3 PM"

**LLM Internal Process**:
1. Parse user query → extract intent (who, what, when, where)
2. Call MCP tool: `fetch_surveillance_events(query_type="entry", time_range={"from": "14:00", "to": "15:00"}, object_class="person")`
3. MCP fetches from OpenSearch → returns 23 entry events
4. LLM processes events → generates natural response

**LLM Response**: "I found 23 people who entered the building between 2 PM and 3 PM. The busiest period was at 2:15 PM with 8 entries through the main entrance. Here's the breakdown:..."

---

## 8. Testing & Demonstration Setup

This section provides a complete standalone testing environment to demonstrate how YOLO models generate data for Netra.AI. Perfect for presentations, POC demos, and understanding the pipeline.

### Testing Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                     TESTING/DEMO ENVIRONMENT                        │
└─────────────────────────────────────────────────────────────────────┘

INPUT: Sample Video File (MP4/AVI)
   │
   ├─→ test_videos/
   │      ├─ entrance_demo.mp4  (30 sec clip with people walking)
   │      ├─ parking_demo.mp4   (car parking scenario)
   │      └─ traffic_demo.mp4   (busy traffic scene)
   │
   ▼
┌──────────────────────────────────────────────────────────────┐
│  STAGE 1: VIDEO READER                                      │
│  - Load video with OpenCV                                   │
│  - Extract frames at 30 FPS                                 │
│  - Save sample frames as images (for visualization)         │
└────────────────────┬─────────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────────┐
│  STAGE 2: YOLO DETECTION                                    │
│  - Process each frame through YOLOv10                       │
│  - Generate detection JSON files                            │
│  - Draw bounding boxes on frames                            │
│  Output: detections/frame_*.json                            │
└────────────────────┬─────────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────────┐
│  STAGE 3: DEEPSORT TRACKING                                 │
│  - Apply tracking to detections                             │
│  - Assign unique track IDs                                  │
│  - Generate tracked objects JSON                            │
│  Output: tracks/frame_*.json                                │
└────────────────────┬─────────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────────┐
│  STAGE 4: TRACK EVENT GENERATION                            │
│  - Identify entry/exit/snapshot events                      │
│  - Generate event JSON files                                │
│  - Create summary statistics                                │
│  Output: events/                                            │
│          ├─ entry_events.json                               │
│          ├─ exit_events.json                                │
│          ├─ snapshot_events.json                            │
│          ├─ anomaly_events.json                             │
│          └─ summary.json                                    │
└────────────────────┬─────────────────────────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────────────────────────┐
│  OUTPUT: VISUALIZATION & DEMO FILES                         │
│  - Annotated video with tracks                              │
│  - Side-by-side comparison images                           │
│  - JSON files for each stage                                │
│  - Statistics dashboard (HTML)                              │
│  - Storage comparison report                                │
└──────────────────────────────────────────────────────────────┘
```

---

### Testing Directory Structure

```
netra-ai-testing/
├── test_videos/               # Input sample videos
│   ├── entrance_demo.mp4
│   ├── parking_demo.mp4
│   └── traffic_demo.mp4
│
├── output/                    # Generated outputs
│   ├── frames/                # Extracted frames
│   │   ├── frame_0001.jpg
│   │   ├── frame_0002.jpg
│   │   └── ...
│   │
│   ├── detections/            # Stage 1: YOLO detections
│   │   ├── frame_0001.json
│   │   ├── frame_0002.json
│   │   └── ...
│   │
│   ├── tracks/                # Stage 2: DeepSORT tracks
│   │   ├── frame_0001.json
│   │   ├── frame_0002.json
│   │   └── ...
│   │
│   ├── events/                # Stage 3: Track events
│   │   ├── entry_events.json
│   │   ├── exit_events.json
│   │   ├── snapshot_events.json
│   │   ├── anomaly_events.json
│   │   └── summary.json
│   │
│   ├── visualizations/        # Annotated images/videos
│   │   ├── annotated_video.mp4
│   │   ├── comparison_frame_0001.jpg
│   │   └── ...
│   │
│   └── reports/               # Statistics and reports
│       ├── dashboard.html
│       ├── storage_analysis.txt
│       └── performance_metrics.json
│
├── models/                    # Pre-downloaded models
│   ├── yolov10n.pt
│   └── deep_sort_weights/
│
└── scripts/                   # Testing scripts
    ├── demo_pipeline.py       # Main demo script
    ├── visualize_results.py   # Generate visualizations
    └── generate_report.py     # Create HTML report
```

---

### Complete Testing Script

Create `demo_pipeline.py`:

```python
"""
Netra.AI Data Pipeline Demonstration
Processes a sample video and generates all intermediate data formats
"""

import cv2
import json
import time
import os
from pathlib import Path
from datetime import datetime
from collections import defaultdict, deque
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# Configuration
INPUT_VIDEO = "test_videos/entrance_demo.mp4"
OUTPUT_DIR = "output"
CAMERA_ID = "demo_cam_entrance"
PROCESS_EVERY_N_FRAMES = 1  # Process all frames for demo
SAVE_VISUALIZATIONS = True

# Create output directories
for subdir in ['frames', 'detections', 'tracks', 'events', 'visualizations', 'reports']:
    Path(f"{OUTPUT_DIR}/{subdir}").mkdir(parents=True, exist_ok=True)

# Initialize models
print("Loading models...")
yolo_model = YOLO('yolov10n.pt')
tracker = DeepSort(max_age=30, n_init=3, max_iou_distance=0.7)
print("✓ Models loaded")

# Statistics tracking
stats = {
    "total_frames": 0,
    "total_detections": 0,
    "total_tracks": 0,
    "entry_events": 0,
    "exit_events": 0,
    "snapshot_events": 0,
    "anomaly_events": 0,
    "processing_time": 0
}

# Track state management
active_tracks = {}
all_events = {
    "entry": [],
    "exit": [],
    "snapshot": [],
    "anomaly": []
}

class TrackState:
    """Track state for demo"""
    def __init__(self, track_id, class_name, timestamp, frame_id):
        self.track_id = track_id
        self.class_name = class_name
        self.first_seen = timestamp
        self.first_frame = frame_id
        self.last_seen = timestamp
        self.last_frame = frame_id
        self.last_snapshot = timestamp
        self.positions = deque(maxlen=30)
        self.entry_written = False
        self.exit_written = False
        self.snapshot_count = 0
        self.stationary_frames = 0
        self.total_distance = 0.0

def process_video():
    """Main video processing loop"""

    print(f"\nProcessing video: {INPUT_VIDEO}")
    cap = cv2.VideoCapture(INPUT_VIDEO)

    if not cap.isOpened():
        print(f"Error: Could not open video {INPUT_VIDEO}")
        return

    fps = int(cap.get(cv2.CAP_PROP_FPS))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / fps

    print(f"Video info: {fps} FPS, {total_frames} frames, {duration:.1f} seconds")

    frame_count = 0
    start_time = time.time()

    # For video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out_video = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        timestamp = frame_count / fps

        # STAGE 1: YOLO Detection
        detections_data = detect_objects(frame, frame_count, timestamp)

        # Save detection JSON (every 10th frame to reduce file count)
        if frame_count % 10 == 0:
            with open(f"{OUTPUT_DIR}/detections/frame_{frame_count:04d}.json", 'w') as f:
                json.dump(detections_data, f, indent=2)

        # STAGE 2: DeepSORT Tracking
        tracks_data = track_objects(detections_data, frame, frame_count, timestamp)

        # Save track JSON (every 10th frame)
        if frame_count % 10 == 0:
            with open(f"{OUTPUT_DIR}/tracks/frame_{frame_count:04d}.json", 'w') as f:
                json.dump(tracks_data, f, indent=2)

        # STAGE 3: Generate track events
        generate_track_events(tracks_data, timestamp, frame_count)

        # STAGE 4: Visualization
        if SAVE_VISUALIZATIONS:
            annotated_frame = draw_annotations(frame.copy(), tracks_data)

            # Initialize video writer
            if out_video is None:
                h, w = annotated_frame.shape[:2]
                out_video = cv2.VideoWriter(
                    f"{OUTPUT_DIR}/visualizations/annotated_video.mp4",
                    fourcc, fps, (w, h)
                )

            out_video.write(annotated_frame)

            # Save sample frames (every 30 frames = 1 sec)
            if frame_count % 30 == 0:
                cv2.imwrite(f"{OUTPUT_DIR}/frames/frame_{frame_count:04d}.jpg", frame)
                cv2.imwrite(
                    f"{OUTPUT_DIR}/visualizations/annotated_frame_{frame_count:04d}.jpg",
                    annotated_frame
                )

        # Update statistics
        stats['total_frames'] = frame_count
        stats['total_detections'] += len(detections_data['detections'])

        # Progress indicator
        if frame_count % 30 == 0:
            progress = (frame_count / total_frames) * 100
            print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)")

    # Cleanup
    cap.release()
    if out_video:
        out_video.release()

    # Finalize remaining tracks
    finalize_all_tracks(timestamp)

    stats['processing_time'] = time.time() - start_time
    stats['total_tracks'] = len(all_events['entry'])
    stats['entry_events'] = len(all_events['entry'])
    stats['exit_events'] = len(all_events['exit'])
    stats['snapshot_events'] = len(all_events['snapshot'])
    stats['anomaly_events'] = len(all_events['anomaly'])

    print(f"\n✓ Processing complete!")
    print(f"  Time: {stats['processing_time']:.2f}s")
    print(f"  Frames: {stats['total_frames']}")
    print(f"  Detections: {stats['total_detections']}")
    print(f"  Tracks: {stats['total_tracks']}")
    print(f"  Events: {stats['entry_events']} entry, {stats['exit_events']} exit, " +
          f"{stats['snapshot_events']} snapshots, {stats['anomaly_events']} anomalies")


def detect_objects(frame, frame_id, timestamp):
    """STAGE 1: YOLO Detection"""
    results = yolo_model(frame, verbose=False)[0]

    detections = []
    for box in results.boxes:
        det = {
            "bbox": {
                "x1": int(box.xyxy[0][0]),
                "y1": int(box.xyxy[0][1]),
                "x2": int(box.xyxy[0][2]),
                "y2": int(box.xyxy[0][3])
            },
            "class_name": results.names[int(box.cls[0])],
            "class_id": int(box.cls[0]),
            "confidence": float(box.conf[0])
        }
        detections.append(det)

    return {
        "frame_id": frame_id,
        "timestamp": timestamp,
        "camera_id": CAMERA_ID,
        "resolution": {"width": frame.shape[1], "height": frame.shape[0]},
        "detections": detections,
        "detection_count": len(detections)
    }


def track_objects(detections_data, frame, frame_id, timestamp):
    """STAGE 2: DeepSORT Tracking"""

    # Convert to DeepSORT format
    detections = []
    for det in detections_data['detections']:
        bbox = det['bbox']
        detections.append((
            [bbox['x1'], bbox['y1'], bbox['x2'] - bbox['x1'], bbox['y2'] - bbox['y1']],
            det['confidence'],
            det['class_name']
        ))

    # Update tracker
    tracks = tracker.update_tracks(detections, frame=frame)

    tracked_objects = []
    for track in tracks:
        if not track.is_confirmed():
            continue

        ltrb = track.to_ltrb()

        # Calculate motion
        velocity_x = 0.0
        velocity_y = 0.0
        if hasattr(track, 'mean') and track.mean is not None:
            velocity_x = float(track.mean[4])
            velocity_y = float(track.mean[5])

        speed = (velocity_x**2 + velocity_y**2)**0.5

        obj = {
            "track_id": track.track_id,
            "class_name": track.get_det_class(),
            "bbox": {
                "x1": int(ltrb[0]),
                "y1": int(ltrb[1]),
                "x2": int(ltrb[2]),
                "y2": int(ltrb[3])
            },
            "confidence": track.get_det_conf(),
            "track_age": track.age,
            "time_since_update": track.time_since_update,
            "motion": {
                "velocity_x": velocity_x,
                "velocity_y": velocity_y,
                "speed": speed
            }
        }
        tracked_objects.append(obj)

    return {
        "frame_id": frame_id,
        "timestamp": timestamp,
        "camera_id": CAMERA_ID,
        "tracked_objects": tracked_objects,
        "track_count": len(tracked_objects)
    }


def generate_track_events(tracks_data, timestamp, frame_id):
    """STAGE 3: Generate track events (entry, exit, snapshot, anomaly)"""

    current_track_ids = set()

    for obj in tracks_data['tracked_objects']:
        track_id = obj['track_id']
        current_track_ids.add(track_id)

        # New track - create entry event
        if track_id not in active_tracks:
            track_state = TrackState(
                track_id, obj['class_name'], timestamp, frame_id
            )
            active_tracks[track_id] = track_state

            # Entry event
            entry_event = {
                "event_id": f"evt_{CAMERA_ID}_{track_id}_entry",
                "event_type": "track_entry",
                "track_id": track_id,
                "class": obj['class_name'],
                "timestamp": timestamp,
                "frame_id": frame_id,
                "camera_id": CAMERA_ID,
                "entry_position": obj['bbox'],
                "confidence": obj['confidence']
            }
            all_events['entry'].append(entry_event)
            track_state.entry_written = True

        else:
            # Update existing track
            track_state = active_tracks[track_id]
            track_state.last_seen = timestamp
            track_state.last_frame = frame_id
            track_state.positions.append(obj['bbox'])

            # Check for snapshot event (every 10 seconds)
            if (timestamp - track_state.last_snapshot) >= 10.0:
                snapshot_event = {
                    "event_id": f"evt_{CAMERA_ID}_{track_id}_snap_{track_state.snapshot_count}",
                    "event_type": "track_snapshot",
                    "track_id": track_id,
                    "class": obj['class_name'],
                    "timestamp": timestamp,
                    "frame_id": frame_id,
                    "camera_id": CAMERA_ID,
                    "current_position": obj['bbox'],
                    "duration_seconds": timestamp - track_state.first_seen
                }
                all_events['snapshot'].append(snapshot_event)
                track_state.last_snapshot = timestamp
                track_state.snapshot_count += 1

            # Check for anomaly (stationary for >5 seconds = 150 frames)
            if obj['motion']['speed'] < 0.1:
                track_state.stationary_frames += 1

                if track_state.stationary_frames == 150:  # Trigger once
                    anomaly_event = {
                        "event_id": f"evt_{CAMERA_ID}_{track_id}_anomaly",
                        "event_type": "anomaly",
                        "anomaly_type": "stationary_extended",
                        "track_id": track_id,
                        "class": obj['class_name'],
                        "timestamp": timestamp,
                        "frame_id": frame_id,
                        "camera_id": CAMERA_ID,
                        "position": obj['bbox'],
                        "anomaly_details": {
                            "description": f"{obj['class_name']} stationary for >5 seconds",
                            "severity": "medium",
                            "stationary_frames": track_state.stationary_frames
                        }
                    }
                    all_events['anomaly'].append(anomaly_event)
            else:
                track_state.stationary_frames = 0

    # Check for lost tracks (exit events)
    for track_id in list(active_tracks.keys()):
        if track_id not in current_track_ids:
            track_state = active_tracks[track_id]

            # Only create exit if track hasn't been seen for >1 second (30 frames)
            if (timestamp - track_state.last_seen) > 1.0 and not track_state.exit_written:
                exit_event = {
                    "event_id": f"evt_{CAMERA_ID}_{track_id}_exit",
                    "event_type": "track_exit",
                    "track_id": track_id,
                    "class": track_state.class_name,
                    "timestamp": timestamp,
                    "frame_id": frame_id,
                    "camera_id": CAMERA_ID,
                    "summary": {
                        "total_duration_seconds": track_state.last_seen - track_state.first_seen,
                        "first_frame": track_state.first_frame,
                        "last_frame": track_state.last_frame,
                        "snapshots_recorded": track_state.snapshot_count
                    }
                }
                all_events['exit'].append(exit_event)
                track_state.exit_written = True
                del active_tracks[track_id]


def finalize_all_tracks(timestamp):
    """Create exit events for all remaining tracks"""
    for track_id, track_state in active_tracks.items():
        if not track_state.exit_written:
            exit_event = {
                "event_id": f"evt_{CAMERA_ID}_{track_id}_exit",
                "event_type": "track_exit",
                "track_id": track_id,
                "class": track_state.class_name,
                "timestamp": timestamp,
                "frame_id": track_state.last_frame,
                "camera_id": CAMERA_ID,
                "summary": {
                    "total_duration_seconds": track_state.last_seen - track_state.first_seen,
                    "first_frame": track_state.first_frame,
                    "last_frame": track_state.last_frame,
                    "snapshots_recorded": track_state.snapshot_count
                }
            }
            all_events['exit'].append(exit_event)


def draw_annotations(frame, tracks_data):
    """Draw bounding boxes and track IDs on frame"""
    for obj in tracks_data['tracked_objects']:
        bbox = obj['bbox']
        track_id = obj['track_id']
        class_name = obj['class_name']

        # Draw bounding box
        cv2.rectangle(frame,
                     (bbox['x1'], bbox['y1']),
                     (bbox['x2'], bbox['y2']),
                     (0, 255, 0), 2)

        # Draw label
        label = f"ID:{track_id} {class_name}"
        cv2.putText(frame, label,
                   (bbox['x1'], bbox['y1'] - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Draw frame info
    info_text = f"Frame: {tracks_data['frame_id']} | Tracks: {tracks_data['track_count']}"
    cv2.putText(frame, info_text, (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    return frame


def save_results():
    """Save all event JSON files and generate reports"""

    # Save event JSONs
    for event_type, events in all_events.items():
        with open(f"{OUTPUT_DIR}/events/{event_type}_events.json", 'w') as f:
            json.dump(events, f, indent=2)

    # Generate summary
    summary = {
        "video_file": INPUT_VIDEO,
        "camera_id": CAMERA_ID,
        "processing_date": datetime.now().isoformat(),
        "statistics": stats,
        "event_counts": {
            "entry": len(all_events['entry']),
            "exit": len(all_events['exit']),
            "snapshot": len(all_events['snapshot']),
            "anomaly": len(all_events['anomaly'])
        },
        "storage_comparison": {
            "frame_by_frame_storage_mb": (stats['total_detections'] * 3) / 1024,
            "event_based_storage_mb": (
                len(all_events['entry']) +
                len(all_events['exit']) +
                len(all_events['snapshot']) +
                len(all_events['anomaly'])
            ) * 1.5 / 1024,
            "reduction_percentage": 0  # Will be calculated
        }
    }

    # Calculate reduction
    frame_storage = summary['storage_comparison']['frame_by_frame_storage_mb']
    event_storage = summary['storage_comparison']['event_based_storage_mb']
    if frame_storage > 0:
        reduction = ((frame_storage - event_storage) / frame_storage) * 100
        summary['storage_comparison']['reduction_percentage'] = round(reduction, 2)

    with open(f"{OUTPUT_DIR}/events/summary.json", 'w') as f:
        json.dump(summary, f, indent=2)

    # Generate text report
    report = f"""
================================================================================
                    NETRA.AI PIPELINE DEMONSTRATION REPORT
================================================================================

Video File: {INPUT_VIDEO}
Camera ID: {CAMERA_ID}
Processing Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

--------------------------------------------------------------------------------
PROCESSING STATISTICS
--------------------------------------------------------------------------------
Total Frames Processed:      {stats['total_frames']}
Total Detections:            {stats['total_detections']}
Total Unique Tracks:         {stats['total_tracks']}
Processing Time:             {stats['processing_time']:.2f} seconds
FPS:                         {stats['total_frames']/stats['processing_time']:.2f}

--------------------------------------------------------------------------------
EVENTS GENERATED
--------------------------------------------------------------------------------
Entry Events:                {len(all_events['entry'])}
Exit Events:                 {len(all_events['exit'])}
Snapshot Events:             {len(all_events['snapshot'])}
Anomaly Events:              {len(all_events['anomaly'])}
Total Events:                {sum(len(e) for e in all_events.values())}

--------------------------------------------------------------------------------
STORAGE COMPARISON
--------------------------------------------------------------------------------
Frame-by-Frame Approach:     {frame_storage:.2f} MB
Event-Based Approach:        {event_storage:.2f} MB
Storage Reduction:           {reduction:.2f}%

--------------------------------------------------------------------------------
OUTPUT FILES GENERATED
--------------------------------------------------------------------------------
✓ Annotated Video:           {OUTPUT_DIR}/visualizations/annotated_video.mp4
✓ Detection JSONs:           {OUTPUT_DIR}/detections/
✓ Track JSONs:               {OUTPUT_DIR}/tracks/
✓ Event JSONs:               {OUTPUT_DIR}/events/
✓ Visualization Frames:      {OUTPUT_DIR}/visualizations/

================================================================================
"""

    with open(f"{OUTPUT_DIR}/reports/demo_report.txt", 'w') as f:
        f.write(report)

    print(report)


if __name__ == "__main__":
    print("\n" + "="*80)
    print(" "*20 + "NETRA.AI PIPELINE DEMONSTRATION")
    print("="*80 + "\n")

    process_video()
    save_results()

    print("\n" + "="*80)
    print("✓ Demonstration complete! Check the 'output' directory for results.")
    print("="*80 + "\n")
```

---

### Running the Demo

#### Step 1: Setup Environment

```bash
# Create testing directory
mkdir netra-ai-testing
cd netra-ai-testing

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install ultralytics deep-sort-realtime opencv-python

# Create directory structure
mkdir -p test_videos output/{frames,detections,tracks,events,visualizations,reports}
```

#### Step 2: Download Sample Video

```bash
# Option 1: Use a sample from internet
wget https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4 \
     -O test_videos/entrance_demo.mp4

# Option 2: Record your own video with phone/webcam

# Option 3: Use publicly available surveillance footage
```

#### Step 3: Run Demo

```bash
python demo_pipeline.py
```

#### Step 4: Review Results

```bash
# View generated files
ls -R output/

# Read summary
cat output/reports/demo_report.txt

# View event JSONs
cat output/events/entry_events.json
cat output/events/summary.json
```

---

### Expected Demo Output

#### Console Output
```
================================================================================
                     NETRA.AI PIPELINE DEMONSTRATION
================================================================================

Loading models...
✓ Models loaded

Processing video: test_videos/entrance_demo.mp4
Video info: 30 FPS, 900 frames, 30.0 seconds
Progress: 10.0% (30/900 frames)
Progress: 20.0% (60/900 frames)
...
Progress: 100.0% (900/900 frames)

✓ Processing complete!
  Time: 45.32s
  Frames: 900
  Detections: 6,347
  Tracks: 23
  Events: 23 entry, 23 exit, 15 snapshots, 2 anomalies

================================================================================
                    NETRA.AI PIPELINE DEMONSTRATION REPORT
================================================================================
...
Storage Reduction:           99.12%
...
```

#### Generated Files

**`output/events/summary.json`**:
```json
{
  "video_file": "test_videos/entrance_demo.mp4",
  "camera_id": "demo_cam_entrance",
  "processing_date": "2026-01-12T14:30:00",
  "statistics": {
    "total_frames": 900,
    "total_detections": 6347,
    "total_tracks": 23,
    "entry_events": 23,
    "exit_events": 23,
    "snapshot_events": 15,
    "anomaly_events": 2,
    "processing_time": 45.32
  },
  "storage_comparison": {
    "frame_by_frame_storage_mb": 18.56,
    "event_based_storage_mb": 0.16,
    "reduction_percentage": 99.12
  }
}
```

**`output/events/entry_events.json`** (sample):
```json
[
  {
    "event_id": "evt_demo_cam_entrance_1_entry",
    "event_type": "track_entry",
    "track_id": 1,
    "class": "person",
    "timestamp": 0.5,
    "frame_id": 15,
    "camera_id": "demo_cam_entrance",
    "entry_position": {
      "x1": 450,
      "y1": 320,
      "x2": 650,
      "y2": 780
    },
    "confidence": 0.9234
  },
  {
    "event_id": "evt_demo_cam_entrance_2_entry",
    "event_type": "track_entry",
    "track_id": 2,
    "class": "person",
    "timestamp": 1.2,
    "frame_id": 36,
    "camera_id": "demo_cam_entrance",
    "entry_position": {
      "x1": 780,
      "y1": 400,
      "x2": 980,
      "y2": 860
    },
    "confidence": 0.8876
  }
]
```

---

### Visualization Examples

The demo generates:

1. **Annotated Video** (`output/visualizations/annotated_video.mp4`)
   - Original video with bounding boxes
   - Track IDs displayed
   - Frame counter overlay

2. **Side-by-Side Frames** (`output/visualizations/annotated_frame_*.jpg`)
   - Before/after comparison
   - Perfect for presentations

3. **Data Flow Diagram** (can be generated with separate script)
   - Visual representation of data transformation

---

### Using Demo for Presentations

#### PowerPoint Integration

1. **Show the architecture diagram** (from this document)
2. **Play annotated video** showing real-time tracking
3. **Display JSON outputs** side-by-side showing data evolution
4. **Show storage reduction stats** from summary.json
5. **Demonstrate query capability** (if integrated with backend)

#### Live Demo Tips

```bash
# Use a short video (30 seconds) for quick demo
# Pre-process to avoid waiting during presentation
# Keep output files ready to show

# Generate HTML dashboard (optional)
python visualize_results.py  # Creates interactive dashboard
```

---

### Customizing the Demo

#### Change Detection Classes
```python
# In demo_pipeline.py, filter specific classes
CLASSES_OF_INTEREST = ['person', 'car', 'bicycle']

# In detect_objects():
if results.names[int(box.cls[0])] not in CLASSES_OF_INTEREST:
    continue
```

#### Adjust Snapshot Interval
```python
# Change from 10 seconds to 5 seconds
if (timestamp - track_state.last_snapshot) >= 5.0:
```

#### Add More Anomaly Types
```python
# Detect fast-moving objects
if obj['motion']['speed'] > 5.0:
    anomaly_event = {
        "anomaly_type": "excessive_speed",
        ...
    }
```

---

## Summary

This document provides the complete pipeline from video capture to LLM-ready data:

1. **Models**: Only 2 lightweight models (31 MB total)
2. **Video Ingestion**: RTSP streams, phone cameras, USB webcams
3. **Processing**: Frame-level detection + tracking (in-memory)
4. **Storage**: Event-based approach (99.5% reduction)
5. **Querying**: MCP tools fetch and correlate on-demand
6. **Testing**: Complete demo script to generate all data formats
7. **Result**: Scalable, efficient, LLM-friendly surveillance system

**Key Insight**: By storing track events instead of frame detections, we reduce storage by 99.5% while making data more meaningful for LLM understanding.

**Demo Insight**: The testing setup allows you to demonstrate the complete data pipeline using a sample video, generating all intermediate JSON formats and visualizations for presentations.
