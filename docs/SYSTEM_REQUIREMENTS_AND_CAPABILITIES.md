# System Requirements and Capabilities - Netra.AI (नेत्र.AI)

## Overview

This document provides comprehensive technical specifications for deploying Netra.AI, covering:
- Model architecture and feature capabilities
- Hardware requirements (CPU, GPU, RAM, storage)
- Memory optimization strategies
- Performance benchmarking methodology
- Deployment options (local, server, cloud)

**Key Principle**: Understanding what each model provides and what hardware it requires is critical for planning your deployment.

---

## Table of Contents

1. [Model Architecture & Feature Capabilities](#1-model-architecture--feature-capabilities)
2. [Hardware Requirements](#2-hardware-requirements)
3. [Memory Analysis & Optimization](#3-memory-analysis--optimization)
4. [Benchmarking Methodology](#4-benchmarking-methodology)
5. [Deployment Options](#5-deployment-options)
6. [Performance Scaling](#6-performance-scaling)

---

## 1. Model Architecture & Feature Capabilities

### 1.1 Models Used in Netra.AI

#### MVP Configuration (2 Models - Recommended Start)

| # | Model | Size | Purpose | What It Provides | What It CANNOT Provide |
|---|-------|------|---------|------------------|------------------------|
| 1 | **YOLOv10n** | 6 MB | Object Detection | • Detects 80 object classes<br>• Bounding box coordinates<br>• Confidence scores<br>• Real-time performance | ❌ Object identity<br>❌ Clothing color/type<br>❌ Action/pose<br>❌ Facial features<br>❌ Cross-camera tracking |
| 2 | **DeepSORT CNN** | 25 MB | Appearance Features | • 128-dim appearance vector<br>• Single-camera tracking<br>• Re-identification within camera<br>• Motion prediction (Kalman Filter) | ❌ Explicit clothing labels<br>❌ Cross-camera matching (needs additional logic)<br>❌ Semantic descriptions |

**Total Model Size**: ~31 MB
**Runtime Memory**: ~1.5-2 GB VRAM, ~6-8 GB RAM (single camera)

---

#### Advanced Configuration (4-5 Models - Optional Enhancement)

| # | Model | Size | Purpose | What It Adds | When You Need It |
|---|-------|------|---------|--------------|------------------|
| 3 | **Clothing Attribute Classifier** | 50 MB | Clothing Detection | • Clothing color: "blue", "red"<br>• Clothing type: "shirt", "jacket"<br>• Upper/lower body attributes | When users need: "Find person in red jacket"<br>Security: Detect specific clothing patterns |
| 4 | **Pose Estimator** (YOLOv8-Pose) | 30 MB | Action Recognition | • 17 body keypoints<br>• Action classification: walking, running, sitting<br>• Gesture detection<br>• Fall detection | Behavioral analysis: "Show running people"<br>Security: Unusual posture detection<br>Safety: Fall detection |
| 5 | **Face Recognition** (Optional) | 50 MB | Identity Tracking | • Face embeddings<br>• Identity matching<br>• Person re-ID across cameras | High-security areas<br>Authorized personnel tracking<br>VIP identification |

**Total Model Size (Advanced)**: ~161 MB
**Runtime Memory**: ~4-6 GB VRAM, ~12-16 GB RAM (single camera)

---

### 1.2 Feature Capability Matrix

What features are available with different model combinations:

| Feature | MVP (2 Models) | +Clothing (3 Models) | +Pose (4 Models) | +Face (5 Models) |
|---------|----------------|----------------------|------------------|------------------|
| **Basic Detection** |||||
| Detect objects (person, car, etc.) | ✅ | ✅ | ✅ | ✅ |
| Count objects | ✅ | ✅ | ✅ | ✅ |
| Object location/bounding box | ✅ | ✅ | ✅ | ✅ |
| **Tracking** |||||
| Track within single camera | ✅ | ✅ | ✅ | ✅ |
| Unique track IDs per camera | ✅ | ✅ | ✅ | ✅ |
| Motion speed/direction | ✅ | ✅ | ✅ | ✅ |
| Cross-camera re-identification | ⚠️ Basic | ✅ Better | ✅ Better | ✅ Best |
| **Appearance** |||||
| Appearance fingerprint (128-dim) | ✅ | ✅ | ✅ | ✅ |
| Clothing color detection | ❌ | ✅ | ✅ | ✅ |
| Clothing type (shirt, jacket) | ❌ | ✅ | ✅ | ✅ |
| **Behavior** |||||
| Basic motion (moving/stationary) | ✅ | ✅ | ✅ | ✅ |
| Action (walking, running, sitting) | ❌ | ❌ | ✅ | ✅ |
| Pose analysis | ❌ | ❌ | ✅ | ✅ |
| Fall detection | ❌ | ❌ | ✅ | ✅ |
| **Identity** |||||
| Anonymous tracking | ✅ | ✅ | ✅ | ✅ |
| Person re-ID (appearance-based) | ⚠️ Basic | ✅ Good | ✅ Good | ✅ Best |
| Face recognition | ❌ | ❌ | ❌ | ✅ |
| Named person tracking | ❌ | ❌ | ❌ | ✅ |
| **LLM Query Capabilities** |||||
| "How many people entered?" | ✅ | ✅ | ✅ | ✅ |
| "Track person who entered at 2 PM" | ✅ | ✅ | ✅ | ✅ |
| "Find person in red jacket" | ❌ | ✅ | ✅ | ✅ |
| "Show people running" | ❌ | ❌ | ✅ | ✅ |
| "Where is John Doe?" | ❌ | ❌ | ❌ | ✅ |

**Legend**:
- ✅ Fully supported
- ⚠️ Partially supported (lower accuracy)
- ❌ Not supported

---

### 1.3 Model Output Examples

#### YOLOv10 Output (Object Detection)

```json
{
  "frame_id": 1234,
  "detections": [
    {
      "class": "person",
      "class_id": 0,
      "bbox": {"x1": 450, "y1": 320, "x2": 650, "y2": 780},
      "confidence": 0.92
    },
    {
      "class": "car",
      "class_id": 2,
      "bbox": {"x1": 1200, "y1": 500, "x2": 1450, "y2": 700},
      "confidence": 0.87
    }
  ]
}
```

**What You Get**: Object type, location, confidence
**What You DON'T Get**: Identity, color, action

---

#### DeepSORT Output (Tracking + Appearance)

```json
{
  "frame_id": 1234,
  "tracks": [
    {
      "track_id": 42,
      "class": "person",
      "bbox": {"x1": 450, "y1": 320, "x2": 650, "y2": 780},
      "appearance_features": [0.82, -0.45, 0.91, ..., 0.34],
      "motion": {
        "velocity_x": 1.2,
        "velocity_y": -0.3,
        "speed": 1.24
      }
    }
  ]
}
```

**What You Get**: Persistent ID, appearance fingerprint, motion
**What You DON'T Get**: Explicit clothing labels, action labels

**Important**: `appearance_features` are 128 numbers that encode visual appearance (color, texture, shape) but are NOT human-readable labels.

---

#### Clothing Classifier Output (Optional)

```json
{
  "track_id": 42,
  "clothing_attributes": {
    "upper_body": {
      "color": "blue",
      "type": "shirt",
      "confidence": 0.89
    },
    "lower_body": {
      "color": "black",
      "type": "pants",
      "confidence": 0.85
    },
    "accessories": ["backpack"]
  }
}
```

**What You Get**: Human-readable clothing descriptions
**Enables**: "Find person in blue shirt" queries

---

#### Pose Estimator Output (Optional)

```json
{
  "track_id": 42,
  "keypoints": [
    {"name": "nose", "x": 550, "y": 350, "confidence": 0.95},
    {"name": "left_shoulder", "x": 520, "y": 420, "confidence": 0.92},
    {"name": "right_shoulder", "x": 580, "y": 420, "confidence": 0.91},
    ...
  ],
  "action": "walking",
  "action_confidence": 0.88
}
```

**What You Get**: Body pose, action classification
**Enables**: "Show people running" queries, fall detection

---

### 1.4 Cross-Camera Re-Identification Logic

**Important**: Even with just 2 models (MVP), you can track people across cameras using **appearance fingerprints** + **temporal/spatial logic**.

#### How It Works (MVP - No Explicit Labels)

```python
# Camera 1: Person exits
track_cam1 = {
    "track_id": 42,
    "appearance_features": [0.82, -0.45, 0.91, ...],  # 128 numbers
    "exit_time": "14:00:30"
}

# Camera 3: Person enters (30 seconds later)
track_cam3 = {
    "track_id": 108,
    "appearance_features": [0.81, -0.46, 0.90, ...],  # 128 numbers
    "entry_time": "14:01:00"
}

# Compare fingerprints
similarity = cosine_similarity(
    track_cam1["appearance_features"],
    track_cam3["appearance_features"]
)
# Result: 0.94 (94% similar)

# Check timing
time_diff = track_cam3["entry_time"] - track_cam1["exit_time"]
# Result: 30 seconds (reasonable walking time)

# Decision
if similarity > 0.85 and 10 < time_diff < 120:
    print("Same person!")  # Track 42 (cam1) = Track 108 (cam3)
```

**You don't need to know "blue shirt"** - the 128 numbers encode that information!

#### With Additional Models (Enhanced)

- **+Clothing Classifier**: Can verify "blue shirt" across cameras explicitly
- **+Pose Estimator**: Can match walking gait pattern (biometric)
- **+Face Recognition**: Can match face even if clothing changes

---

### 1.5 Recommended Model Configuration by Use Case

| Use Case | Models Needed | Reasoning |
|----------|---------------|-----------|
| **General Surveillance** | MVP (2 models) | Count people, track movement, basic queries |
| **Security Checkpoints** | MVP + Clothing (3 models) | Identify suspicious clothing, match descriptions |
| **Safety Monitoring** | MVP + Pose (4 models) | Detect falls, unusual behavior, crowd dynamics |
| **Access Control** | MVP + Face (5 models) | Authorized personnel tracking, VIP alerts |
| **Retail Analytics** | MVP + Clothing (3 models) | Customer flow, dwell time, appearance demographics |
| **Smart City** | MVP (2 models) | Vehicle/pedestrian counts, traffic patterns, cost-effective |

**Netra.AI MVP Recommendation**: Start with 2 models, add others based on user feedback.

---

## 2. Hardware Requirements

### 2.1 Critical Understanding: Model Size ≠ Runtime Memory

**Common Misconception**:
> "YOLOv10n is 6 MB, so I only need 6 MB of memory"

**Reality**:
```
YOLOv10n Model File on Disk: 6 MB

BUT at Runtime (Inference):
├─ Model weights loaded in VRAM: ~200 MB (FP32 format)
├─ Intermediate feature maps: ~300 MB (activations during forward pass)
├─ Input tensor (1920x1080 RGB): ~25 MB per frame
├─ Output tensors (predictions): ~50 MB
├─ CUDA context + PyTorch overhead: ~400 MB
├─ Frame buffer (batch processing): ~200 MB
└─ Total VRAM Usage: ~1.2 GB

Plus System RAM:
├─ Python interpreter + libraries: ~1.5 GB
├─ Video frame buffer (decoded): ~300 MB per stream
├─ Tracking state (100 active tracks): ~500 MB
├─ Application logic + buffers: ~1 GB
├─ Operating system: ~4 GB
└─ Total RAM Usage: ~7.3 GB
```

**Key Takeaway**: A 6 MB model can use **200x more memory** at runtime!

---

### 2.2 Hardware Requirements Breakdown

#### For MVP (2 Models: YOLO + DeepSORT)

##### Single Camera (Development/Testing)

| Component | Minimum | Recommended | Why It Matters |
|-----------|---------|-------------|----------------|
| **GPU** | RTX 3060 (6 GB VRAM) | RTX 4060 (8 GB VRAM) | YOLO inference runs on GPU; 6 GB handles 1-2 streams |
| **System RAM** | 16 GB DDR4 | 32 GB DDR5 | Video decoding, tracking state, Python overhead |
| **CPU** | 6-core (i5-12500H) | 8-core (i7-13700H) | Video decoding (H.264), preprocessing, DeepSORT logic |
| **Storage** | 256 GB SATA SSD | 512 GB NVMe SSD | Fast IO for frame buffers, event logs |
| **Network** | 100 Mbps | 1 Gbps | RTSP streams, OpenSearch writes, MCP queries |

**Example Laptops**:
- **Budget**: Lenovo Legion 5 (RTX 3060, 16 GB, i5) - ~$1000-1200
- **Recommended**: ASUS ROG Strix (RTX 4060, 32 GB, i7) - ~$1500-1800

---

##### Multi-Camera (4 Cameras - Production)

| Component | Minimum | Recommended | Why It Matters |
|-----------|---------|-------------|----------------|
| **GPU** | RTX 4060 Ti (8 GB) | RTX 4070 (12 GB) | 4 cameras × ~1.5 GB = 6 GB (need headroom) |
| **System RAM** | 32 GB DDR4 | 64 GB DDR5 | 4 cameras × ~8 GB = 32 GB (need headroom) |
| **CPU** | 8-core (i7-13700H) | 12-core (i9-13900H) | 4 parallel video decoders + tracking |
| **Storage** | 512 GB NVMe SSD | 1 TB NVMe SSD | Event storage, logs, model cache |
| **Network** | 1 Gbps | 2.5 Gbps | 4 RTSP streams + OpenSearch + dashboard |

**Example Systems**:
- **Laptop**: MSI Creator Z16 (RTX 4070, 64 GB, i9) - ~$2500-3000
- **Desktop**: Custom PC (RTX 4080, 64 GB, i9-14900K) - ~$2500-3000
- **Server**: Dell PowerEdge (A6000, 128 GB, Xeon) - ~$8000-10000

---

#### For Advanced Configuration (4-5 Models)

##### Single Camera

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **GPU** | RTX 4060 (8 GB) | RTX 4070 (12 GB) |
| **System RAM** | 32 GB | 64 GB |
| **CPU** | 8-core | 12-core |
| **Storage** | 512 GB NVMe | 1 TB NVMe |

##### Multi-Camera (4 Cameras)

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **GPU** | RTX 4080 (16 GB) | RTX 4090 (24 GB) |
| **System RAM** | 64 GB | 128 GB |
| **CPU** | 12-core | 16-core |
| **Storage** | 1 TB NVMe | 2 TB NVMe RAID |

---

### 2.3 Memory Usage Detailed Analysis

#### VRAM (GPU Memory) Usage

| Component | MVP (2 Models) | Advanced (5 Models) |
|-----------|----------------|---------------------|
| **YOLOv10n** | 200 MB | 200 MB |
| **DeepSORT CNN** | 120 MB | 120 MB |
| **Clothing Classifier** | - | 150 MB |
| **Pose Estimator** | - | 180 MB |
| **Face Recognition** | - | 200 MB |
| **CUDA Context** | 400 MB | 600 MB |
| **Frame Tensors** | 300 MB | 400 MB |
| **Buffers/Overhead** | 200 MB | 300 MB |
| **Total per Camera** | **~1.2 GB** | **~2.15 GB** |
| **4 Cameras (Sequential)** | **~1.5 GB** | **~2.5 GB** |
| **4 Cameras (Parallel)** | **~5 GB** | **~9 GB** |

**Sequential vs Parallel**:
- **Sequential**: Process cameras one after another using same model instance
  - Lower VRAM (reuse memory)
  - Lower FPS per camera
- **Parallel**: Load 4 model instances, process simultaneously
  - Higher VRAM (4× memory)
  - Higher FPS per camera

---

#### System RAM Usage

| Component | Per Camera | 4 Cameras |
|-----------|------------|-----------|
| **Python Runtime** | 1.5 GB | 1.5 GB (shared) |
| **Video Decoder Buffer** | 300 MB | 1.2 GB |
| **Tracking State** | 500 MB | 2 GB |
| **OpenSearch Client** | 200 MB | 200 MB (shared) |
| **Application Logic** | 1 GB | 1.5 GB |
| **Operating System** | 4 GB | 4 GB (shared) |
| **Buffers/Overhead** | 500 MB | 2 GB |
| **Total** | **~8 GB** | **~12.4 GB** |

**Recommendation**:
- Single camera: 16 GB RAM (2× headroom)
- 4 cameras: 32 GB RAM (2.5× headroom)

---

#### Storage Requirements

| Data Type | Per Camera/Day | 4 Cameras/Day | 1 Month |
|-----------|----------------|---------------|---------|
| **Track Events (JSON)** | 1.1 GB | 4.4 GB | 132 GB |
| **Application Logs** | 100 MB | 400 MB | 12 GB |
| **Model Cache** | 50 MB (one-time) | 50 MB | 50 MB |
| **Temp Buffers** | 500 MB (rotating) | 2 GB | 2 GB |
| **Total** | **~1.75 GB** | **~7 GB** | **~146 GB** |

**Recommendation**:
- Single camera: 256 GB storage (6-month capacity)
- 4 cameras: 512 GB - 1 TB storage (6-month capacity)

---

### 2.4 CPU vs GPU Workload Distribution

| Task | Processor | % of Time | Why |
|------|-----------|-----------|-----|
| **Video Decoding (H.264)** | CPU | 30% | FFmpeg/OpenCV uses CPU for codec |
| **Frame Preprocessing** | CPU | 10% | Color conversion, resizing |
| **YOLO Inference** | GPU | 40% | CNN forward pass |
| **DeepSORT Feature Extraction** | GPU | 10% | CNN forward pass |
| **Tracking Logic (Kalman, Hungarian)** | CPU | 5% | Mathematical algorithms |
| **Storage/Networking** | CPU | 5% | OpenSearch writes, RTSP receive |

**Key Insight**: CPU handles 45% of workload! Weak CPU = bottleneck.

**Why Good CPU Matters**:
```python
# This happens 30 times per second per camera:

# Step 1: Video decoding (CPU-bound)
ret, frame = cap.read()  # H.264 decode on CPU
# If CPU slow: dropped frames, stuttering

# Step 2: Preprocessing (CPU-bound)
frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
frame_resized = cv2.resize(frame_rgb, (640, 640))

# Step 3: Inference (GPU-bound)
results = yolo_model(frame_resized)  # Fast on GPU

# Step 4: Tracking (CPU-bound)
tracks = tracker.update_tracks(results)
# Kalman Filter, Hungarian Algorithm on CPU

# Weak CPU = Steps 1,2,4 become bottleneck
```

---

### 2.5 Recommended Hardware Configurations

#### Configuration A: Budget Dev Setup (~$1200)

```
Laptop: Lenovo Legion 5
├─ GPU: RTX 3060 (6 GB VRAM)
├─ RAM: 16 GB DDR4
├─ CPU: Intel i5-12500H (6-core)
├─ Storage: 512 GB NVMe SSD
└─ Use Case: 1-2 cameras, MVP only, development/testing
```

**Performance**:
- 1 camera @ 1080p: 25-30 FPS
- 2 cameras @ 720p: 20-25 FPS

---

#### Configuration B: Recommended Production (~$1800)

```
Laptop: ASUS ROG Strix G16
├─ GPU: RTX 4060 (8 GB VRAM)
├─ RAM: 32 GB DDR5
├─ CPU: Intel i7-13700H (8-core)
├─ Storage: 1 TB NVMe SSD
└─ Use Case: 4 cameras, MVP only, production
```

**Performance**:
- 4 cameras @ 1080p: 20-25 FPS
- 4 cameras @ 720p: 30 FPS

---

#### Configuration C: High-Performance Desktop (~$2800)

```
Custom Desktop
├─ GPU: RTX 4070 Ti (12 GB VRAM)
├─ RAM: 64 GB DDR5
├─ CPU: Intel i9-14900K (12-core)
├─ Storage: 2 TB NVMe SSD
├─ Cooling: Liquid cooling
└─ Use Case: 6-8 cameras, advanced models, production
```

**Performance**:
- 8 cameras @ 1080p: 25-30 FPS
- 4 cameras @ 1080p with all 5 models: 25-30 FPS

---

#### Configuration D: Enterprise Server (~$10,000)

```
Dell PowerEdge R750
├─ GPU: NVIDIA A6000 (48 GB VRAM)
├─ RAM: 128 GB DDR4 ECC
├─ CPU: Dual Xeon Gold (32 cores total)
├─ Storage: 4 TB NVMe RAID
├─ Network: 10 Gbps
└─ Use Case: 20+ cameras, all models, enterprise
```

**Performance**:
- 20 cameras @ 1080p: 30 FPS
- 10 cameras @ 4K: 20-25 FPS

---

## 3. Memory Analysis & Optimization

### 3.1 Memory Optimization Strategies

#### Strategy 1: Model Quantization (FP32 → FP16)

**Concept**: Reduce model precision from 32-bit floats to 16-bit floats

```python
from ultralytics import YOLO

# Load model
model = YOLO('yolov10n.pt')

# Export to TensorRT with FP16
model.export(format='engine', half=True, device=0)

# Load optimized model
optimized_model = YOLO('yolov10n.engine')
```

**Benefits**:
- VRAM reduction: ~40-50%
- Inference speed: ~30-40% faster
- Accuracy loss: <1% (negligible)

**Results**:
- Before: 1.2 GB VRAM per camera
- After: ~700 MB VRAM per camera
- 4 cameras: 5 GB → 2.8 GB VRAM

**When to Use**: Always use for production if GPU supports TensorRT (RTX series)

---

#### Strategy 2: Input Resolution Reduction

**Concept**: Process lower resolution frames

```python
# Original: 1920x1080
frame = cap.read()
results = yolo_model(frame)  # ~1.2 GB VRAM

# Optimized: 1280x720
frame = cap.read()
frame_720p = cv2.resize(frame, (1280, 720))
results = yolo_model(frame_720p)  # ~700 MB VRAM
```

**Benefits**:
- VRAM reduction: ~40%
- Inference speed: ~50% faster
- Accuracy loss: ~5-10% (acceptable for most use cases)

**Trade-offs**:
- Smaller objects harder to detect
- Less precise bounding boxes
- Good for wide-area monitoring, not close-up detail

**Recommendation**:
- Outdoor/parking: 720p is fine
- Indoor/close-up: Use 1080p

---

#### Strategy 3: Batch Processing (Sequential Processing)

**Concept**: Process cameras one-by-one instead of parallel

```python
# Parallel (High VRAM):
for camera_id, stream in cameras.items():
    thread = threading.Thread(target=process_camera, args=(camera_id, stream))
    thread.start()
# VRAM: 4 cameras × 1.2 GB = 4.8 GB

# Sequential (Low VRAM):
for camera_id, stream in cameras.items():
    process_camera(camera_id, stream)
# VRAM: 1.2 GB (reused for each camera)
```

**Benefits**:
- VRAM reduction: 75% (for 4 cameras)
- Works on lower-end GPUs

**Trade-offs**:
- FPS per camera reduced by 4× (if 4 cameras)
- Example: 30 FPS → 7.5 FPS per camera

**When to Use**: Limited GPU memory, low FPS acceptable

---

#### Strategy 4: Frame Skipping

**Concept**: Process every Nth frame instead of all frames

```python
frame_count = 0
SKIP_FRAMES = 2  # Process every 2nd frame

while True:
    ret, frame = cap.read()
    frame_count += 1

    if frame_count % SKIP_FRAMES == 0:
        results = yolo_model(frame)
        tracks = tracker.update_tracks(results, frame)
    else:
        # Just update tracker with prediction
        tracks = tracker.predict()
```

**Benefits**:
- CPU reduction: 50% (skip every other frame)
- GPU reduction: 50%
- RAM reduction: ~30%

**Trade-offs**:
- Tracking accuracy reduced for fast-moving objects
- May lose short-duration tracks

**When to Use**:
- Slow-moving scenes (parking lots)
- CPU/GPU limited
- Not recommended for high-traffic areas

---

#### Strategy 5: Dynamic Resolution Scaling

**Concept**: Adjust resolution based on scene complexity

```python
def get_optimal_resolution(frame):
    # Detect number of objects in frame
    results_low = yolo_model(resize(frame, 640))
    num_objects = len(results_low.boxes)

    if num_objects < 5:
        return 640  # Low resolution for simple scenes
    elif num_objects < 15:
        return 960  # Medium resolution
    else:
        return 1280  # High resolution for crowded scenes

while True:
    frame = cap.read()
    resolution = get_optimal_resolution(frame)
    frame_resized = cv2.resize(frame, (resolution, resolution))
    results = yolo_model(frame_resized)
```

**Benefits**:
- Average VRAM reduction: 30-40%
- Maintains accuracy for crowded scenes

**Trade-offs**:
- Variable FPS
- More complex logic

---

#### Strategy 6: Model Pruning (Advanced)

**Concept**: Remove unnecessary neurons/layers from model

```python
# Use NVIDIA TensorRT or PyTorch pruning
import torch
from torch.nn.utils import prune

# Prune 30% of connections
prune.l1_unstructured(model.layer, name='weight', amount=0.3)
```

**Benefits**:
- Model size reduction: 30-50%
- Inference speed: 20-30% faster
- VRAM reduction: 25-40%

**Trade-offs**:
- Requires retraining/fine-tuning
- Accuracy loss: 2-5%
- Advanced technique

**When to Use**: Edge deployment, extreme resource constraints

---

### 3.2 Memory Optimization Summary

| Strategy | VRAM Saved | Speed Gain | Accuracy Loss | Complexity |
|----------|------------|------------|---------------|------------|
| **FP16 Quantization** | 40-50% | +30-40% | <1% | Low |
| **720p Resolution** | 40% | +50% | 5-10% | Very Low |
| **Sequential Processing** | 75% (4 cams) | -75% FPS | 0% | Low |
| **Frame Skip (2×)** | 30% | +50% | 5% | Low |
| **Dynamic Resolution** | 30-40% | Variable | 2-5% | Medium |
| **Model Pruning** | 30-40% | +20-30% | 2-5% | High |

**Recommended Combination for Production**:
```
FP16 Quantization + 720p Resolution = 65% VRAM reduction, minimal accuracy loss
```

---

### 3.3 Optimization Implementation Example

Complete optimized pipeline:

```python
import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# OPTIMIZATION 1: Use FP16 quantized model
yolo_model = YOLO('yolov10n.engine')  # TensorRT FP16

# OPTIMIZATION 2: Lower resolution
TARGET_RESOLUTION = (1280, 720)  # 720p instead of 1080p

# OPTIMIZATION 3: Frame skipping
PROCESS_EVERY_N_FRAMES = 2

# Initialize tracker
tracker = DeepSort(max_age=30, n_init=3)

def process_camera_optimized(camera_id, rtsp_url):
    cap = cv2.VideoCapture(rtsp_url)
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        frame_count += 1

        # OPTIMIZATION 2: Resize to 720p
        frame_resized = cv2.resize(frame, TARGET_RESOLUTION)

        # OPTIMIZATION 3: Skip frames
        if frame_count % PROCESS_EVERY_N_FRAMES == 0:
            # Process frame
            results = yolo_model(frame_resized)
            tracks = tracker.update_tracks(results, frame_resized)

            # Store events
            check_storage_triggers(camera_id, tracks)
        else:
            # Just predict without detection (DeepSORT prediction)
            tracks = tracker.predict()

    cap.release()

# Before optimization: 1.2 GB VRAM, 30 FPS
# After optimization: ~500 MB VRAM, 30 FPS (effective 15 FPS per camera)
```

**Result**:
- VRAM: 1.2 GB → 500 MB (**58% reduction**)
- Can run 8 cameras on 6 GB GPU instead of 4

---

## 4. Benchmarking Methodology

### 4.1 Key Performance Metrics

| Metric | Target (MVP) | How to Measure | Why It Matters |
|--------|--------------|----------------|----------------|
| **FPS per Camera** | 20-30 FPS | Frame counter + timer | Real-time responsiveness |
| **GPU VRAM Usage** | <1.5 GB/cam | `nvidia-smi` | Determines camera capacity |
| **System RAM Usage** | <8 GB/cam | `psutil.virtual_memory()` | Prevents OOM crashes |
| **CPU Usage** | <60% per cam | `psutil.cpu_percent()` | Headroom for other tasks |
| **Detection Latency** | <50 ms | Time YOLO inference | Query responsiveness |
| **Tracking Latency** | <20 ms | Time DeepSORT update | Real-time tracking |
| **End-to-End Latency** | <100 ms | Frame capture → event storage | Overall system lag |
| **Storage Write Rate** | <10 events/sec | Count OpenSearch writes | Storage scalability |

---

### 4.2 Benchmarking Script

Create `benchmark_pipeline.py`:

```python
"""
Netra.AI Performance Benchmarking Script
Measures FPS, memory usage, latency, and resource utilization
"""

import cv2
import time
import psutil
import GPUtil
import numpy as np
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort
from collections import deque

# Configuration
TEST_VIDEO = "test_videos/entrance_demo.mp4"
TEST_DURATION = 60  # seconds
RESOLUTION = (1920, 1080)

# Initialize models
yolo_model = YOLO('yolov10n.pt')
tracker = DeepSort(max_age=30, n_init=3)

# Metrics storage
metrics = {
    "fps": deque(maxlen=100),
    "detection_latency": deque(maxlen=100),
    "tracking_latency": deque(maxlen=100),
    "vram_usage": deque(maxlen=100),
    "ram_usage": deque(maxlen=100),
    "cpu_usage": deque(maxlen=100)
}

def get_gpu_memory():
    """Get current GPU memory usage in MB"""
    gpus = GPUtil.getGPUs()
    if gpus:
        return gpus[0].memoryUsed
    return 0

def get_ram_usage():
    """Get current RAM usage in MB"""
    return psutil.virtual_memory().used / (1024**2)

def get_cpu_usage():
    """Get current CPU usage percentage"""
    return psutil.cpu_percent(interval=0.1)

def benchmark_pipeline():
    """Run benchmark test"""
    print("Starting benchmark...")
    print(f"Test duration: {TEST_DURATION} seconds")
    print(f"Resolution: {RESOLUTION}")

    cap = cv2.VideoCapture(TEST_VIDEO)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, RESOLUTION[0])
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, RESOLUTION[1])

    start_time = time.time()
    frame_count = 0

    while (time.time() - start_time) < TEST_DURATION:
        # Measure frame time
        frame_start = time.time()

        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Loop video
            continue

        frame_count += 1

        # Measure detection latency
        detection_start = time.time()
        results = yolo_model(frame, verbose=False)[0]
        detection_time = (time.time() - detection_start) * 1000  # ms
        metrics["detection_latency"].append(detection_time)

        # Convert detections for DeepSORT
        detections = []
        for box in results.boxes:
            bbox = box.xyxy[0].cpu().numpy()
            detections.append((
                [int(bbox[0]), int(bbox[1]),
                 int(bbox[2] - bbox[0]), int(bbox[3] - bbox[1])],
                float(box.conf[0]),
                results.names[int(box.cls[0])]
            ))

        # Measure tracking latency
        tracking_start = time.time()
        tracks = tracker.update_tracks(detections, frame=frame)
        tracking_time = (time.time() - tracking_start) * 1000  # ms
        metrics["tracking_latency"].append(tracking_time)

        # Calculate FPS
        frame_time = time.time() - frame_start
        fps = 1.0 / frame_time if frame_time > 0 else 0
        metrics["fps"].append(fps)

        # Measure resource usage (every 10 frames to reduce overhead)
        if frame_count % 10 == 0:
            metrics["vram_usage"].append(get_gpu_memory())
            metrics["ram_usage"].append(get_ram_usage())
            metrics["cpu_usage"].append(get_cpu_usage())

        # Print progress
        if frame_count % 100 == 0:
            elapsed = time.time() - start_time
            print(f"Progress: {elapsed:.1f}s / {TEST_DURATION}s "
                  f"| FPS: {np.mean(metrics['fps']):.1f} "
                  f"| VRAM: {np.mean(metrics['vram_usage']):.0f} MB")

    cap.release()

    # Calculate statistics
    total_time = time.time() - start_time
    print("\n" + "="*80)
    print("BENCHMARK RESULTS")
    print("="*80)

    print(f"\nFrames Processed: {frame_count}")
    print(f"Total Time: {total_time:.2f} seconds")
    print(f"Average FPS: {np.mean(metrics['fps']):.2f}")
    print(f"Min FPS: {np.min(metrics['fps']):.2f}")
    print(f"Max FPS: {np.max(metrics['fps']):.2f}")

    print(f"\nDetection Latency:")
    print(f"  Average: {np.mean(metrics['detection_latency']):.2f} ms")
    print(f"  Min: {np.min(metrics['detection_latency']):.2f} ms")
    print(f"  Max: {np.max(metrics['detection_latency']):.2f} ms")
    print(f"  95th percentile: {np.percentile(metrics['detection_latency'], 95):.2f} ms")

    print(f"\nTracking Latency:")
    print(f"  Average: {np.mean(metrics['tracking_latency']):.2f} ms")
    print(f"  Min: {np.min(metrics['tracking_latency']):.2f} ms")
    print(f"  Max: {np.max(metrics['tracking_latency']):.2f} ms")
    print(f"  95th percentile: {np.percentile(metrics['tracking_latency'], 95):.2f} ms")

    print(f"\nGPU VRAM Usage:")
    print(f"  Average: {np.mean(metrics['vram_usage']):.0f} MB")
    print(f"  Peak: {np.max(metrics['vram_usage']):.0f} MB")

    print(f"\nSystem RAM Usage:")
    print(f"  Average: {np.mean(metrics['ram_usage']):.0f} MB")
    print(f"  Peak: {np.max(metrics['ram_usage']):.0f} MB")

    print(f"\nCPU Usage:")
    print(f"  Average: {np.mean(metrics['cpu_usage']):.1f}%")
    print(f"  Peak: {np.max(metrics['cpu_usage']):.1f}%")

    # Scalability estimate
    vram_per_camera = np.mean(metrics['vram_usage'])
    ram_per_camera = np.mean(metrics['ram_usage'])

    print(f"\nScalability Estimate:")
    print(f"  VRAM per camera: {vram_per_camera:.0f} MB")
    print(f"  RAM per camera: {ram_per_camera:.0f} MB")

    # Assuming GPU has 8 GB VRAM
    max_cameras_vram = int(8000 / vram_per_camera)
    max_cameras_ram = int(16000 / ram_per_camera)  # Assuming 16 GB RAM

    print(f"  Max cameras (8 GB VRAM): ~{max_cameras_vram}")
    print(f"  Max cameras (16 GB RAM): ~{max_cameras_ram}")
    print(f"  Recommended: {min(max_cameras_vram, max_cameras_ram) - 1} cameras")

    print("\n" + "="*80)

if __name__ == "__main__":
    benchmark_pipeline()
```

---

### 4.3 Example Benchmark Results

#### Test System: RTX 4060 Laptop (8 GB VRAM, 32 GB RAM, i7-13700H)

```
================================================================================
BENCHMARK RESULTS
================================================================================

Frames Processed: 1800
Total Time: 60.23 seconds
Average FPS: 29.89
Min FPS: 25.12
Max FPS: 31.45

Detection Latency:
  Average: 28.34 ms
  Min: 22.15 ms
  Max: 42.78 ms
  95th percentile: 35.67 ms

Tracking Latency:
  Average: 12.45 ms
  Min: 8.23 ms
  Max: 18.92 ms
  95th percentile: 15.34 ms

GPU VRAM Usage:
  Average: 1247 MB
  Peak: 1389 MB

System RAM Usage:
  Average: 7823 MB
  Peak: 8456 MB

CPU Usage:
  Average: 42.3%
  Peak: 58.7%

Scalability Estimate:
  VRAM per camera: 1247 MB
  RAM per camera: 7823 MB
  Max cameras (8 GB VRAM): ~6
  Max cameras (16 GB RAM): ~2
  Recommended: 1 cameras

================================================================================
```

**Analysis**: RAM is the bottleneck, not VRAM. Need 32 GB RAM for 4 cameras.

---

### 4.4 Benchmarking Best Practices

1. **Use Representative Test Data**
   - Similar scene complexity to production
   - Similar lighting conditions
   - Realistic number of objects

2. **Warm-up Period**
   - Run for 10-20 seconds before measuring
   - Allows CUDA kernels to optimize
   - Stabilizes memory allocation

3. **Multiple Runs**
   - Run benchmark 3-5 times
   - Average results
   - Check for consistency

4. **Measure Peak vs Average**
   - Peak usage determines capacity
   - Average usage shows typical load

5. **Test Different Scenarios**
   - Empty scene (baseline)
   - Crowded scene (stress test)
   - Mixed conditions (realistic)

---

## 5. Deployment Options

### 5.1 Local Development Setup

**Use Case**: Development, testing, POC demos

#### Hardware
- Laptop with RTX 3060+ (6 GB VRAM)
- 16 GB RAM minimum
- 256 GB SSD

#### Software Stack
```bash
# Operating System
Ubuntu 22.04 LTS or Windows 11

# Python Environment
Python 3.10+
CUDA 12.1
cuDNN 8.9

# Install dependencies
pip install ultralytics deep-sort-realtime opencv-python
pip install opensearch-py chromadb anthropic
pip install fastapi uvicorn socketio
```

#### Deployment Steps
```bash
# 1. Clone repository
git clone https://github.com/yourusername/netra-ai.git
cd netra-ai

# 2. Setup environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Download models
python scripts/download_models.py

# 4. Configure cameras
cp config.example.yaml config.yaml
# Edit config.yaml with camera URLs

# 5. Start services
python start_services.py
```

**Pros**:
- Easy setup
- Fast iteration
- No infrastructure costs

**Cons**:
- Limited scalability
- No redundancy
- Manual management

---

### 5.2 Single Server Deployment

**Use Case**: Small-medium installations (4-10 cameras)

#### Hardware (Example: Dell PowerEdge R750)
```
Server Specifications:
├─ GPU: NVIDIA RTX A4000 (16 GB VRAM) × 1
├─ RAM: 64 GB DDR4 ECC
├─ CPU: Xeon Silver 4314 (16 cores)
├─ Storage: 2 TB NVMe SSD
├─ Network: 10 Gbps Ethernet
├─ Power: Redundant PSU
└─ Cost: ~$6,000-8,000
```

#### Software Architecture
```
┌─────────────────────────────────────────────┐
│          Dell PowerEdge R750                │
├─────────────────────────────────────────────┤
│  Docker Containers:                         │
│  ├─ netra-ai-detector (YOLO + DeepSORT)    │
│  ├─ netra-ai-backend (FastAPI)             │
│  ├─ netra-ai-frontend (React)              │
│  ├─ opensearch (Data storage)              │
│  ├─ chromadb (Vector embeddings)           │
│  ├─ ollama (LLM inference)                 │
│  └─ nginx (Reverse proxy)                  │
├─────────────────────────────────────────────┤
│  Operating System: Ubuntu 22.04 LTS        │
└─────────────────────────────────────────────┘
```

#### Docker Compose Setup

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  detector:
    build: ./detector
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
    volumes:
      - ./models:/app/models
      - ./config:/app/config
    depends_on:
      - opensearch
    restart: unless-stopped

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENSEARCH_HOST=opensearch
      - CHROMADB_HOST=chromadb
      - OLLAMA_HOST=ollama
    depends_on:
      - opensearch
      - chromadb
      - ollama
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://localhost:8000
    restart: unless-stopped

  opensearch:
    image: opensearchproject/opensearch:2.11.0
    environment:
      - discovery.type=single-node
      - OPENSEARCH_JAVA_OPTS=-Xms4g -Xmx4g
    volumes:
      - opensearch-data:/usr/share/opensearch/data
    restart: unless-stopped

  chromadb:
    image: chromadb/chroma:latest
    volumes:
      - chromadb-data:/chroma/chroma
    restart: unless-stopped

  ollama:
    image: ollama/ollama:latest
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
    volumes:
      - ollama-data:/root/.ollama
    restart: unless-stopped

  nginx:
    image: nginx:latest
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - backend
      - frontend
    restart: unless-stopped

volumes:
  opensearch-data:
  chromadb-data:
  ollama-data:
```

**Deployment**:
```bash
docker-compose up -d
```

**Pros**:
- Containerized (easy management)
- Better performance than laptop
- Suitable for production

**Cons**:
- Single point of failure
- Limited to ~10 cameras
- Manual scaling

---

### 5.3 Cloud Deployment (AWS)

**Use Case**: Large-scale deployments, multi-location, high availability

#### AWS Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      AWS Cloud                              │
├─────────────────────────────────────────────────────────────┤
│  VPC: 10.0.0.0/16                                          │
│                                                             │
│  Public Subnet (10.0.1.0/24)                              │
│  ├─ Application Load Balancer                              │
│  └─ NAT Gateway                                            │
│                                                             │
│  Private Subnet (10.0.2.0/24)                             │
│  ├─ EC2 Instances (g5.2xlarge) × 3                        │
│  │   ├─ Netra.AI Detector                                 │
│  │   ├─ Backend API                                       │
│  │   └─ Auto Scaling Group                                │
│  │                                                          │
│  ├─ OpenSearch Service (r6g.large.search) × 3             │
│  ├─ ElastiCache Redis (cache.r6g.large) × 2               │
│  └─ RDS PostgreSQL (db.r6g.large) × 2                     │
│                                                             │
│  Storage:                                                   │
│  ├─ S3: Model storage, video clips                        │
│  └─ EFS: Shared configuration                              │
│                                                             │
│  Monitoring:                                                │
│  ├─ CloudWatch: Metrics, logs, alarms                     │
│  └─ X-Ray: Distributed tracing                            │
└─────────────────────────────────────────────────────────────┘
```

#### EC2 Instance Types

| Instance Type | vCPU | RAM | GPU | VRAM | $/hour | Use Case |
|---------------|------|-----|-----|------|--------|----------|
| **g5.xlarge** | 4 | 16 GB | A10G | 24 GB | $1.01 | 4-6 cameras |
| **g5.2xlarge** | 8 | 32 GB | A10G | 24 GB | $1.21 | 8-10 cameras |
| **g5.4xlarge** | 16 | 64 GB | A10G | 24 GB | $1.62 | 15-20 cameras |
| **g5.12xlarge** | 48 | 192 GB | A10G × 4 | 96 GB | $5.67 | 60-80 cameras |

#### Terraform Deployment

Create `main.tf`:

```hcl
provider "aws" {
  region = "us-east-1"
}

# VPC and Networking
resource "aws_vpc" "netra_vpc" {
  cidr_block = "10.0.0.0/16"

  tags = {
    Name = "netra-ai-vpc"
  }
}

# Public Subnet
resource "aws_subnet" "public" {
  vpc_id            = aws_vpc.netra_vpc.id
  cidr_block        = "10.0.1.0/24"
  availability_zone = "us-east-1a"

  tags = {
    Name = "netra-ai-public"
  }
}

# Private Subnet
resource "aws_subnet" "private" {
  vpc_id            = aws_vpc.netra_vpc.id
  cidr_block        = "10.0.2.0/24"
  availability_zone = "us-east-1a"

  tags = {
    Name = "netra-ai-private"
  }
}

# Security Group for EC2
resource "aws_security_group" "netra_ec2" {
  name        = "netra-ai-ec2-sg"
  description = "Security group for Netra.AI EC2 instances"
  vpc_id      = aws_vpc.netra_vpc.id

  ingress {
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/16"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Launch Template
resource "aws_launch_template" "netra_ai" {
  name_prefix   = "netra-ai-"
  image_id      = "ami-0c55b159cbfafe1f0"  # Deep Learning AMI
  instance_type = "g5.2xlarge"

  user_data = base64encode(<<-EOF
              #!/bin/bash
              cd /home/ubuntu
              git clone https://github.com/yourusername/netra-ai.git
              cd netra-ai
              ./deploy.sh
              EOF
  )

  iam_instance_profile {
    name = aws_iam_instance_profile.netra_ai.name
  }

  vpc_security_group_ids = [aws_security_group.netra_ec2.id]
}

# Auto Scaling Group
resource "aws_autoscaling_group" "netra_ai" {
  desired_capacity    = 3
  max_size            = 10
  min_size            = 2
  vpc_zone_identifier = [aws_subnet.private.id]

  launch_template {
    id      = aws_launch_template.netra_ai.id
    version = "$Latest"
  }

  tag {
    key                 = "Name"
    value               = "netra-ai-instance"
    propagate_at_launch = true
  }
}

# Application Load Balancer
resource "aws_lb" "netra_ai" {
  name               = "netra-ai-alb"
  internal           = false
  load_balancer_type = "application"
  security_groups    = [aws_security_group.alb.id]
  subnets            = [aws_subnet.public.id]
}

# OpenSearch Domain
resource "aws_opensearch_domain" "netra_ai" {
  domain_name    = "netra-ai-search"
  engine_version = "OpenSearch_2.11"

  cluster_config {
    instance_type  = "r6g.large.search"
    instance_count = 3
  }

  ebs_options {
    ebs_enabled = true
    volume_size = 100
  }
}

# S3 Bucket for Models
resource "aws_s3_bucket" "models" {
  bucket = "netra-ai-models"
}
```

**Deploy**:
```bash
terraform init
terraform plan
terraform apply
```

#### Cost Estimation (Monthly)

| Component | Specification | $/month | Notes |
|-----------|---------------|---------|-------|
| **EC2** | g5.2xlarge × 3 | ~$2,620 | 24/7 operation |
| **OpenSearch** | r6g.large × 3 | ~$1,200 | Data storage |
| **Load Balancer** | ALB | ~$40 | Traffic distribution |
| **Data Transfer** | 1 TB/month | ~$90 | Video streams, API |
| **S3 Storage** | 500 GB | ~$12 | Models, clips |
| **CloudWatch** | Logs, metrics | ~$50 | Monitoring |
| **Total** | | **~$4,012/month** | 20-30 cameras |

**Pros**:
- Auto-scaling
- High availability
- Managed services
- Global deployment

**Cons**:
- Higher cost
- Cloud dependency
- Complexity

---

### 5.4 Hybrid Deployment (Edge + Cloud)

**Use Case**: Multiple locations with centralized monitoring

```
┌──────────────────┐
│   Location 1     │
│  Edge Device     │  ──┐
│  (4 cameras)     │    │
└──────────────────┘    │
                        │
┌──────────────────┐    │    ┌─────────────────────┐
│   Location 2     │    │    │                     │
│  Edge Device     │  ──┼───▶│   AWS Cloud         │
│  (6 cameras)     │    │    │   - Data aggregation│
└──────────────────┘    │    │   - Analytics       │
                        │    │   - Dashboard       │
┌──────────────────┐    │    │   - Long-term storage│
│   Location 3     │    │    │                     │
│  Edge Device     │  ──┘    └─────────────────────┘
│  (8 cameras)     │
└──────────────────┘
```

**Edge Device**: NVIDIA Jetson AGX Orin (64 GB)
- Processes cameras locally
- Stores events locally (7 days)
- Syncs to cloud periodically
- Cost: ~$2,000 per location

**Cloud**: AWS (minimal)
- Centralized dashboard
- Long-term storage
- Cross-location analytics
- Cost: ~$500/month

**Pros**:
- Reduced bandwidth
- Local processing (low latency)
- Works offline
- Lower cloud costs

**Cons**:
- Edge device management
- Synchronization complexity
- Higher upfront cost

---

## 6. Performance Scaling

### 6.1 Single Camera to Multi-Camera Scaling

| Cameras | VRAM (GB) | RAM (GB) | CPU Cores | FPS/Camera | Total Cost |
|---------|-----------|----------|-----------|------------|------------|
| **1** | 2 | 16 | 6 | 30 | $1,200 (laptop) |
| **2** | 3 | 24 | 6 | 25 | $1,200 |
| **4** | 6 | 32 | 8 | 20 | $1,800 (laptop) |
| **8** | 12 | 64 | 12 | 20 | $3,000 (desktop) |
| **16** | 24 | 128 | 24 | 20 | $10,000 (server) |
| **32** | 48 | 256 | 48 | 20 | $25,000 (server × 2) |

---

### 6.2 Scaling Strategies

#### Strategy 1: Vertical Scaling (Single Machine)

**Approach**: Bigger GPU, more RAM

```
Start: RTX 3060 (6 GB), 16 GB RAM → 2 cameras
Upgrade: RTX 4070 (12 GB), 32 GB RAM → 4-6 cameras
Upgrade: RTX 4090 (24 GB), 64 GB RAM → 8-12 cameras
```

**Pros**: Simple, no distributed system complexity
**Cons**: Limited by single machine capacity (~12 cameras max)

---

#### Strategy 2: Horizontal Scaling (Multiple Machines)

**Approach**: Distribute cameras across machines

```
Machine 1: 8 cameras → RTX 4070, 64 GB RAM
Machine 2: 8 cameras → RTX 4070, 64 GB RAM
Machine 3: 8 cameras → RTX 4070, 64 GB RAM
Total: 24 cameras
```

**Pros**: Unlimited scaling, fault tolerance
**Cons**: Complex architecture, data synchronization

---

#### Strategy 3: Cloud Auto-Scaling

**Approach**: Dynamic EC2 instances based on load

```python
# CloudWatch triggers Auto Scaling
if gpu_usage > 80%:
    add_instance()  # Launch new g5.2xlarge
elif gpu_usage < 30%:
    remove_instance()  # Terminate idle instance
```

**Pros**: Cost-efficient, handles peaks
**Cons**: Cloud costs, cold start latency

---

## Summary

### Key Takeaways

1. **Models** (MVP):
   - 2 models (YOLOv10 + DeepSORT)
   - 31 MB on disk, ~1.5 GB VRAM at runtime
   - Sufficient for 90% of surveillance use cases

2. **Hardware** (Minimum):
   - GPU: 6 GB VRAM (RTX 3060)
   - RAM: 16 GB (32 GB recommended)
   - CPU: 6-core
   - Storage: 256 GB SSD

3. **Optimization**:
   - FP16 quantization: 40-50% VRAM reduction
   - 720p resolution: Acceptable for most scenarios
   - Sequential processing: Lower VRAM, reduced FPS

4. **Deployment**:
   - Local: $1,200-1,800 (laptop)
   - Server: $6,000-10,000 (10-20 cameras)
   - Cloud: $4,000/month (AWS, 20-30 cameras)

5. **Scaling**:
   - Vertical: Up to 12 cameras per machine
   - Horizontal: Unlimited with distributed architecture
   - Cloud: Auto-scaling for variable loads

### Next Steps

1. **Development**: Start with MVP (2 models) on laptop
2. **Testing**: Benchmark with your actual cameras
3. **Optimization**: Apply FP16 + 720p if needed
4. **Production**: Deploy based on camera count and budget
5. **Scaling**: Add models/hardware as requirements evolve

---

**Document Version**: 1.0
**Last Updated**: 2026-01-12
**Author**: Netra.AI Development Team