# Project Synopsis
## Netra.AI (नेत्र.AI) - AI-Powered Smart Surveillance System

**Version:** 2.0 (Updated)
**Last Updated:** January 2026
**Status:** Final Specification Ready

---

## Project Information

| Field | Details |
|-------|---------|
| **Academic Year** | 2025-2026 |
| **Degree** | B.Tech Final Year Project |
| **Department** | Computer Science & Engineering |
| **Project Type** | AI + Computer Vision + Real-time Systems |

---

## 1. Project Title

**"Netra.AI (नेत्र.AI): Intelligent Surveillance System with Face Recognition, Zone Management & Natural Language Interface"**

*"Netra" (नेत्र) means "The Eye" in Sanskrit - Intelligent Eyes for Modern Security*

---

## 2. Project Tagline

> **"Ask Your Cameras in Plain English - Get Instant Answers, Not Hours of Playback"**

---

## 3. Problem Statement

### 3.1 Current Challenges in Surveillance

Traditional CCTV surveillance systems are **passive recording devices** that create massive amounts of video data but provide minimal intelligence:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PROBLEMS WITH TRADITIONAL SURVEILLANCE                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ❌ MASSIVE STORAGE                    ❌ NO IDENTITY MANAGEMENT             │
│  ┌─────────────────────────────┐      ┌─────────────────────────────┐       │
│  │ 1TB+ per camera per month   │      │ Cannot identify individuals │       │
│  │ Raw video stored 24/7       │      │ No face recognition         │       │
│  │ 99% footage never reviewed  │      │ No cross-camera tracking    │       │
│  └─────────────────────────────┘      └─────────────────────────────┘       │
│                                                                              │
│  ❌ MANUAL REVIEW BURDEN               ❌ DELAYED RESPONSE                   │
│  ┌─────────────────────────────┐      ┌─────────────────────────────┐       │
│  │ Hours to find one incident  │      │ Threats discovered AFTER    │       │
│  │ Human fatigue = missed events│      │ No proactive zone alerts    │       │
│  │ No semantic search ability  │      │ Motion detection only       │       │
│  └─────────────────────────────┘      └─────────────────────────────┘       │
│                                                                              │
│  ❌ NO INTELLIGENT QUERYING            ❌ NO CONTEXT AWARENESS               │
│  ┌─────────────────────────────┐      ┌─────────────────────────────┐       │
│  │ Can't ask "Who came at 3PM?"│      │ Records everything but      │       │
│  │ Must know exact timestamps  │      │ understands nothing         │       │
│  │ No natural language support │      │ No behavioral analysis      │       │
│  └─────────────────────────────┘      └─────────────────────────────┘       │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Market Need

Organizations need surveillance systems that are:

| Need | Current State | Required State |
|------|---------------|----------------|
| **Storage** | 1TB/camera/month | <50GB/camera/month |
| **Search** | Manual timestamp-based | Natural language queries |
| **Alerts** | Motion-only, post-incident | Real-time zone violations |
| **Identity** | None | Face recognition + tracking |
| **Intelligence** | Passive recording | Context-aware AI analysis |

---

## 4. Proposed Solution

### 4.1 System Overview

**Netra.AI** transforms passive CCTV into an intelligent security assistant by combining:

1. **Real-Time AI Detection & Tracking** (YOLOv8 + ByteTrack)
2. **Face Recognition System** (InsightFace + FAISS)
3. **Zone-Based Security Alerts** (Restricted/Loitering/Counting zones)
4. **Track-Based Efficient Storage** (99.5% storage reduction)
5. **Natural Language Interface** (LLM + RAG)
6. **Posture Detection** (MediaPipe for fall detection)

### 4.2 Core Innovation: Track-Based Storage

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       TRACK-BASED STORAGE INNOVATION                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  TRADITIONAL APPROACH:                                                       │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  30 frames/sec × 3600 sec = 108,000 frames/hour                     │    │
│  │  24 hours × 108,000 = 2,592,000 frames/day                          │    │
│  │  ~30 GB per camera per day                                          │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  NETRA.AI APPROACH:                                                         │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Store ONLY meaningful events:                                       │    │
│  │                                                                      │    │
│  │  • track_entry      → Object first appears                          │    │
│  │  • track_exit       → Object leaves view                            │    │
│  │  • track_snapshot   → Periodic update (every 10 sec)                │    │
│  │  • zone_violation   → Entry into restricted zone                    │    │
│  │  • loitering        → Exceeded time threshold                       │    │
│  │  • face_recognized  → Known face identified                         │    │
│  │  • face_unknown     → Unknown face detected                         │    │
│  │  • anomaly          → Fall detection, stationary object             │    │
│  │                                                                      │    │
│  │  Result: ~100-500 events/day instead of 2.5M frames                 │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  STORAGE COMPARISON:                                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Traditional:  30 GB/camera/day                                     │    │
│  │  Netra.AI:     50-100 MB/camera/day (events + clips)               │    │
│  │  Reduction:    99.5%+                                               │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Solution Comparison

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    NETRA.AI vs TRADITIONAL SURVEILLANCE                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Traditional CCTV                     Netra.AI                              │
│  ───────────────────                  ───────────────────                   │
│                                                                              │
│  ❌ Record everything         ───▶    ✅ Store only events (99.5% less)    │
│  ❌ Manual timestamp search   ───▶    ✅ Natural language queries          │
│  ❌ Post-incident discovery   ───▶    ✅ Real-time zone alerts             │
│  ❌ No identification         ───▶    ✅ Face recognition + tracking       │
│  ❌ Motion detection only     ───▶    ✅ AI-powered event understanding    │
│  ❌ No behavioral analysis    ───▶    ✅ Loitering & anomaly detection     │
│  ❌ Isolated cameras          ───▶    ✅ Cross-camera person tracking      │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. System Architecture

### 5.1 Architecture Approach

**Microservice Architecture** (Recommended for team development):

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    NETRA.AI MICROSERVICE ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────────┐         ┌──────────────────────┐                          │
│  │   Frontend   │  REST   │    Main Backend      │                          │
│  │   (React)    │────────▶│    (Port 8000)       │                          │
│  │   Port 3000  │         │                      │                          │
│  └──────────────┘         │  • Cameras API       │                          │
│                           │  • Events API        │                          │
│                           │  • Zones API         │                          │
│                           │  • Faces API         │                          │
│                           │  • Chat API ─────────┼──┐                       │
│                           │  • AI Pipeline       │  │                       │
│                           └──────────────────────┘  │ Internal REST         │
│                                      │              │                       │
│                                      │              ▼                       │
│                           ┌──────────▼──────────────────────────┐          │
│                           │      Intelligence Service           │          │
│                           │         (Port 8001)                 │          │
│                           │                                     │          │
│                           │  • LLM Client (Groq/Ollama)        │          │
│                           │  • RAG Pipeline                     │          │
│                           │  • Report Generation                │          │
│                           │  • MCP Tools                        │          │
│                           └─────────────────────────────────────┘          │
│                                                                              │
│  BENEFITS:                                                                  │
│  ✓ Team members can work independently                                     │
│  ✓ Intelligence service can scale separately                               │
│  ✓ Easy to swap LLM providers (Groq ↔ Ollama)                             │
│  ✓ Frontend talks to single backend (simpler)                              │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

*Note: A monolithic approach (single backend) is also viable for simpler deployments.*

### 5.2 System Components

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         NETRA.AI SYSTEM ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                           ┌─────────────────────┐                           │
│                           │   NETRA DASHBOARD   │                           │
│                           │     (React + JSX)    │                          │
│                           │                     │                           │
│                           │  • Live Camera Grid │                           │
│                           │  • Event Timeline   │                           │
│                           │  • Zone Editor      │                           │
│                           │  • Face Manager     │                           │
│                           │  • Netra Chat (LLM) │                           │
│                           │  • Alert Panel      │                           │
│                           └──────────┬──────────┘                           │
│                                      │                                       │
│                           SSE (Events) + REST API                           │
│                                      │                                       │
│                           ┌──────────▼──────────┐                           │
│                           │   NETRA API SERVER  │                           │
│                           │     (FastAPI)       │                           │
│                           │                     │                           │
│                           │ /api/netra/cameras  │                           │
│                           │ /api/netra/events   │                           │
│                           │ /api/netra/zones    │                           │
│                           │ /api/netra/faces    │                           │
│                           │ /api/netra/chat     │                           │
│                           └──────────┬──────────┘                           │
│                                      │                                       │
│               ┌──────────────────────┼──────────────────────┐               │
│               │                      │                      │               │
│               ▼                      ▼                      ▼               │
│  ┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐    │
│  │ CAMERA PROCESS 1   │  │ CAMERA PROCESS 2   │  │ CAMERA PROCESS N   │    │
│  │                    │  │                    │  │                    │    │
│  │ ┌────────────────┐ │  │ ┌────────────────┐ │  │ ┌────────────────┐ │    │
│  │ │   YOLOv8n     │ │  │ │   YOLOv8n     │ │  │ │   YOLOv8n     │ │    │
│  │ │   (Detector)   │ │  │ │   (Detector)   │ │  │ │   (Detector)   │ │    │
│  │ └───────┬────────┘ │  │ └───────┬────────┘ │  │ └───────┬────────┘ │    │
│  │         ▼          │  │         ▼          │  │         ▼          │    │
│  │ ┌────────────────┐ │  │ ┌────────────────┐ │  │ ┌────────────────┐ │    │
│  │ │   ByteTrack     │ │  │ │   ByteTrack     │ │  │ │   ByteTrack     │ │    │
│  │ │   (Tracker)    │ │  │ │   (Tracker)    │ │  │ │   (Tracker)    │ │    │
│  │ └───────┬────────┘ │  │ └───────┬────────┘ │  │ └───────┬────────┘ │    │
│  │         ▼          │  │         ▼          │  │         ▼          │    │
│  │ ┌────────────────┐ │  │ ┌────────────────┐ │  │ ┌────────────────┐ │    │
│  │ │  InsightFace   │ │  │ │  InsightFace   │ │  │ │  InsightFace   │ │    │
│  │ │  (Face Recog)  │ │  │ │  (Face Recog)  │ │  │ │  (Face Recog)  │ │    │
│  │ └───────┬────────┘ │  │ └───────┬────────┘ │  │ └───────┬────────┘ │    │
│  │         ▼          │  │         ▼          │  │         ▼          │    │
│  │ ┌────────────────┐ │  │ ┌────────────────┐ │  │ ┌────────────────┐ │    │
│  │ │  Zone Checker  │ │  │ │  Zone Checker  │ │  │ │  Zone Checker  │ │    │
│  │ │  + Pose Detect │ │  │ │  + Pose Detect │ │  │ │  + Pose Detect │ │    │
│  │ └────────────────┘ │  │ └────────────────┘ │  │ └────────────────┘ │    │
│  └─────────┬──────────┘  └─────────┬──────────┘  └─────────┬──────────┘    │
│            │                       │                       │                │
│            └───────────────────────┼───────────────────────┘                │
│                                    │                                        │
│                                    ▼                                        │
│                    ┌───────────────────────────────┐                        │
│                    │      EVENT AGGREGATOR         │                        │
│                    │  + Natural Language Generator │                        │
│                    └───────────────┬───────────────┘                        │
│                                    │                                        │
│          ┌─────────────────────────┼─────────────────────────┐             │
│          │                         │                         │             │
│          ▼                         ▼                         ▼             │
│  ┌───────────────┐         ┌───────────────┐         ┌───────────────┐     │
│  │  OPENSEARCH   │         │   CHROMADB    │         │     MINIO     │     │
│  │               │         │               │         │               │     │
│  │ netra_events  │         │ event_vectors │         │ camera-clips  │     │
│  │ netra_tracks  │         │ face_vectors  │         │ face-images   │     │
│  │ netra_zones   │         │               │         │ snapshots     │     │
│  │ netra_faces   │         │               │         │               │     │
│  └───────┬───────┘         └───────┬───────┘         └───────────────┘     │
│          │                         │                                        │
│          └─────────────────────────┘                                        │
│                         │                                                   │
│                         ▼                                                   │
│          ┌───────────────────────────────────┐                             │
│          │      LLM SERVICE (Ollama)         │                             │
│          │                                   │                             │
│          │  Model: Llama 3.2 (3B)           │                             │
│          │  Embeddings: nomic-embed-text     │                             │
│          │  RAG: ChromaDB retrieval          │                             │
│          │  MCP Tools: Query cameras/events  │                             │
│          └───────────────────────────────────┘                             │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                              INPUT SOURCES                                  │
│                                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐       │
│  │ RTSP Camera │  │ USB Webcam  │  │ IP Camera   │  │ Video File  │       │
│  │  (NVR/DVR)  │  │  (Local)    │  │  (HTTP)     │  │  (Testing)  │       │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Data Flow Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA DATA FLOW PIPELINE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  STAGE 1: FRAME CAPTURE                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Video Source ──▶ Frame Extractor ──▶ Preprocessor                  │    │
│  │  Output: RGB Frame (640x480+), 30 FPS capture                       │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 2: OBJECT DETECTION (YOLOv8)                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Input:  Preprocessed frame                                         │    │
│  │  Model:  YOLOv8n.pt (6MB, NMS-free)                               │    │
│  │  Output: [{bbox, class_name, class_id, confidence}, ...]           │    │
│  │  Classes: 80 COCO classes (person, car, bag, etc.)                 │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 3: OBJECT TRACKING (ByteTrack)                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Input:  Detections from YOLO                                       │    │
│  │  Model:  ByteTrack (25MB appearance model)                          │    │
│  │  Output: [{track_id, bbox, class, velocity, age}, ...]             │    │
│  │                                                                      │    │
│  │  Key Features:                                                       │    │
│  │  • Persistent IDs across frames                                     │    │
│  │  • Re-identification after occlusion                                │    │
│  │  • Motion prediction (Kalman filter)                                │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                    ┌─────────────────┴─────────────────┐                    │
│                    │                                   │                    │
│                    ▼                                   ▼                    │
│  STAGE 4a: FACE RECOGNITION              STAGE 4b: POSTURE DETECTION       │
│  ┌──────────────────────────────┐       ┌──────────────────────────────┐   │
│  │  (Only for class="person")   │       │  (Only for class="person")   │   │
│  │                              │       │                              │   │
│  │  Model: InsightFace buffalo_l│       │  Model: MediaPipe Pose       │   │
│  │  Index: FAISS (512-dim)      │       │                              │   │
│  │  Threshold: 0.50 similarity  │       │  Detectable:                 │   │
│  │                              │       │  • Standing, Sitting         │   │
│  │  Output:                     │       │  • Walking, Running          │   │
│  │  • face_id (if known)        │       │  • Fallen (ANOMALY)          │   │
│  │  • name                      │       │  • Crouching (suspicious)    │   │
│  │  • similarity score          │       │                              │   │
│  │  • is_known: true/false      │       │  Output: posture, landmarks  │   │
│  └──────────────────────────────┘       └──────────────────────────────┘   │
│                    │                                   │                    │
│                    └─────────────────┬─────────────────┘                    │
│                                      ▼                                       │
│  STAGE 5: ZONE CHECKING                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  For each track, check against defined zones:                       │    │
│  │                                                                      │    │
│  │  🔴 RESTRICTED ZONE                                                  │    │
│  │     • Immediate alert on ANY entry                                  │    │
│  │     • Severity: 9/10 (Critical)                                     │    │
│  │     • Use: Server rooms, vaults, emergency exits                    │    │
│  │                                                                      │    │
│  │  🟠 LOITERING ZONE                                                   │    │
│  │     • Alert after threshold time (e.g., 30 seconds)                 │    │
│  │     • Severity: 5/10 (Warning)                                      │    │
│  │     • Use: Entrances, ATMs, parking lots                            │    │
│  │                                                                      │    │
│  │  🟢 COUNTING ZONE                                                    │    │
│  │     • Track entry/exit for analytics                                │    │
│  │     • Severity: 2/10 (Info)                                         │    │
│  │     • Use: Room occupancy, foot traffic                             │    │
│  │                                                                      │    │
│  │  Algorithm: Point-in-polygon (Ray casting)                          │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 6: EVENT GENERATION                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Track State Manager determines what events to emit:                │    │
│  │                                                                      │    │
│  │  ┌────────────────────┬────────────────────────────────────────────┐│    │
│  │  │ EVENT TYPE         │ TRIGGER CONDITION                         ││    │
│  │  ├────────────────────┼────────────────────────────────────────────┤│    │
│  │  │ track_entry        │ New track_id first confirmed              ││    │
│  │  │ track_exit         │ Track missing for >1 second               ││    │
│  │  │ track_snapshot     │ Every 10 seconds for active tracks        ││    │
│  │  │ zone_violation     │ Entry into restricted zone                ││    │
│  │  │ loitering          │ Exceeded loitering threshold              ││    │
│  │  │ face_recognized    │ Known face identified                     ││    │
│  │  │ face_unknown       │ Unknown face detected                     ││    │
│  │  │ anomaly            │ Fall detected, extended stationary        ││    │
│  │  └────────────────────┴────────────────────────────────────────────┘│    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 7: NATURAL LANGUAGE DESCRIPTION                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Each event gets a human-readable description for LLM/RAG:          │    │
│  │                                                                      │    │
│  │  Examples:                                                          │    │
│  │  • "John Doe entered the lobby at 14:30 through main entrance"     │    │
│  │  • "Unknown person detected in server room (RESTRICTED ZONE)"      │    │
│  │  • "Person loitering in parking lot for 45 seconds"                │    │
│  │  • "Person fell down near exit door at 15:22"                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 8: STORAGE & STREAMING                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌───────────┐  │    │
│  │  │ OpenSearch  │  │  ChromaDB   │  │    MinIO    │  │    SSE    │  │    │
│  │  │             │  │             │  │             │  │  Stream   │  │    │
│  │  │ Full event  │  │ Event       │  │ Video clips │  │           │  │    │
│  │  │ documents   │  │ embeddings  │  │ Face images │  │ Real-time │  │    │
│  │  │ (searchable)│  │ (semantic)  │  │ Snapshots   │  │ to UI     │  │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Key Features

### 6.1 Real-Time Detection & Tracking

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DETECTION & TRACKING SYSTEM                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  YOLOV10 OBJECT DETECTION                                                   │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Model: YOLOv8n (Nano)                                             │    │
│  │  Size: ~6 MB                                                         │    │
│  │  Classes: 80 COCO classes                                           │    │
│  │  Architecture: NMS-free end-to-end (faster than YOLOv8)            │    │
│  │                                                                      │    │
│  │  Detectable Objects:                                                 │    │
│  │  • People (person)                                                   │    │
│  │  • Vehicles (car, truck, bus, motorcycle, bicycle)                  │    │
│  │  • Animals (dog, cat, bird, etc.)                                   │    │
│  │  • Objects (backpack, handbag, suitcase, cell phone, laptop)        │    │
│  │  • Furniture (chair, couch, bed, dining table)                      │    │
│  │                                                                      │    │
│  │  Performance:                                                        │    │
│  │  • GPU (RTX 3060): ~60 FPS detection only                          │    │
│  │  • CPU (i7): ~15 FPS detection only                                 │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  BYTETRACK OBJECT TRACKING                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Library: supervision (sv.ByteTrack)                                │    │
│  │  Size: Built-in (no separate model file)                            │    │
│  │                                                                      │    │
│  │  Configuration:                                                      │    │
│  │  • track_activation_threshold: 0.25                                 │    │
│  │  • lost_track_buffer: 30 frames                                     │    │
│  │  • minimum_matching_threshold: 0.8                                  │    │
│  │  • frame_rate: 30                                                   │    │
│  │                                                                      │    │
│  │  Why ByteTrack:                                                      │    │
│  │  ✅ Built into ultralytics/supervision (no extra deps)             │    │
│  │  ✅ Proven in App-V10 (already working code)                        │    │
│  │  ✅ Fast and lightweight                                            │    │
│  │                                                                      │    │
│  │  Output per track:                                                  │    │
│  │  • track_id: Persistent ID across frames                            │    │
│  │  • bbox: Current bounding box                                       │    │
│  │  • velocity: Motion vector (x, y)                                   │    │
│  │  • age: Frames since first seen                                     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  COMBINED PERFORMANCE:                                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Configuration          │ Expected FPS │ Cameras Supported          │    │
│  │  ───────────────────────┼──────────────┼───────────────────────     │    │
│  │  CPU only (i7)          │ 5-10 FPS     │ 1-2 cameras                │    │
│  │  GPU (RTX 3060)         │ 20-30 FPS    │ 2-4 cameras                │    │
│  │  GPU (RTX 4080)         │ 40-60 FPS    │ 4-6 cameras                │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Face Recognition System

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       FACE RECOGNITION SYSTEM                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ARCHITECTURE                                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  REGISTRATION FLOW:                                                  │    │
│  │  ┌─────────┐    ┌───────────────┐    ┌─────────────┐                │    │
│  │  │ Upload  │───▶│  InsightFace  │───▶│    FAISS    │                │    │
│  │  │ Image   │    │  buffalo_l    │    │   Index     │                │    │
│  │  │         │    │  (512-dim     │    │  (Cosine    │                │    │
│  │  │         │    │   embedding)  │    │  Similarity)│                │    │
│  │  └─────────┘    └───────────────┘    └─────────────┘                │    │
│  │                                                                      │    │
│  │  IDENTIFICATION FLOW:                                                │    │
│  │  ┌─────────┐    ┌───────────────┐    ┌─────────────┐    ┌────────┐ │    │
│  │  │ Detect  │───▶│   Extract     │───▶│   FAISS     │───▶│ Match/ │ │    │
│  │  │ Face in │    │  Embedding    │    │   Search    │    │Unknown │ │    │
│  │  │ Frame   │    │  (512-dim)    │    │  (k=1)      │    │        │ │    │
│  │  └─────────┘    └───────────────┘    └─────────────┘    └────────┘ │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  CONFIGURATION                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Model: InsightFace buffalo_l                                       │    │
│  │  Size: ~100 MB                                                       │    │
│  │  Embedding Dimension: 512                                            │    │
│  │  Similarity Threshold: 0.50 (adjustable)                            │    │
│  │  Face Quality Threshold: 0.60                                        │    │
│  │  Index Type: FAISS IndexFlatIP (Inner Product)                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  EVENTS GENERATED                                                           │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  face_recognized:                                                    │    │
│  │  {                                                                   │    │
│  │    "event_type": "face_recognized",                                 │    │
│  │    "face_id": "face_john_doe_01",                                   │    │
│  │    "name": "John Doe",                                               │    │
│  │    "similarity": 0.87,                                               │    │
│  │    "camera_id": "cam_lobby_01",                                     │    │
│  │    "natural_description": "John Doe identified in lobby at 14:30"  │    │
│  │  }                                                                   │    │
│  │                                                                      │    │
│  │  face_unknown:                                                       │    │
│  │  {                                                                   │    │
│  │    "event_type": "face_unknown",                                    │    │
│  │    "is_known": false,                                                │    │
│  │    "severity": 5,                                                    │    │
│  │    "natural_description": "Unknown person detected in server room" │    │
│  │  }                                                                   │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  USE CASES                                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  ✅ Register employees for automatic identification                 │    │
│  │  ✅ Alert on unknown faces in restricted areas                      │    │
│  │  ✅ Track person movement timeline across cameras                   │    │
│  │  ✅ Whitelist faces for specific zones                              │    │
│  │  ✅ Query "Show me all John Doe sightings today"                    │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.3 Zone-Based Security Alerts

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       ZONE MANAGEMENT SYSTEM                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ZONE TYPES                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  🔴 RESTRICTED ZONE                                                  │    │
│  │  ┌─────────────────────────────────────────────────────────────┐    │    │
│  │  │  Trigger:    Immediate alert on ANY entry                   │    │    │
│  │  │  Severity:   9/10 (Critical)                                │    │    │
│  │  │  Color:      Red                                            │    │    │
│  │  │  Use Cases:  Server rooms, cash vaults, emergency exits     │    │    │
│  │  │  Options:    Whitelist specific face_ids                    │    │    │
│  │  └─────────────────────────────────────────────────────────────┘    │    │
│  │                                                                      │    │
│  │  🟠 LOITERING ZONE                                                   │    │
│  │  ┌─────────────────────────────────────────────────────────────┐    │    │
│  │  │  Trigger:    Alert after time threshold exceeded            │    │    │
│  │  │  Severity:   5/10 (Warning)                                 │    │    │
│  │  │  Color:      Orange                                         │    │    │
│  │  │  Config:     time_threshold (default: 30 seconds)           │    │    │
│  │  │  Use Cases:  Building entrances, ATM areas, parking lots    │    │    │
│  │  └─────────────────────────────────────────────────────────────┘    │    │
│  │                                                                      │    │
│  │  🟢 COUNTING ZONE                                                    │    │
│  │  ┌─────────────────────────────────────────────────────────────┐    │    │
│  │  │  Trigger:    Track entry/exit for analytics                 │    │    │
│  │  │  Severity:   2/10 (Info)                                    │    │    │
│  │  │  Color:      Green                                          │    │    │
│  │  │  Metrics:    entry_count, exit_count, current_occupancy     │    │    │
│  │  │  Use Cases:  Room occupancy, foot traffic, capacity mgmt    │    │    │
│  │  └─────────────────────────────────────────────────────────────┘    │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ZONE SCHEMA                                                                │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  {                                                                   │    │
│  │    "zone_id": "zone_server_room_01",                                │    │
│  │    "name": "Server Room Entrance",                                  │    │
│  │    "camera_id": "cam_hallway_01",                                   │    │
│  │    "type": "restricted",                                            │    │
│  │    "polygon": [                                                     │    │
│  │      {"x": 0.2, "y": 0.3},                                         │    │
│  │      {"x": 0.6, "y": 0.3},                                         │    │
│  │      {"x": 0.6, "y": 0.8},                                         │    │
│  │      {"x": 0.2, "y": 0.8}                                          │    │
│  │    ],                                                               │    │
│  │    "rules": {                                                       │    │
│  │      "time_threshold": null,                                        │    │
│  │      "allowed_face_ids": ["face_admin_01", "face_admin_02"],       │    │
│  │      "active_hours": {"start": "18:00", "end": "08:00"}            │    │
│  │    }                                                                 │    │
│  │  }                                                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ZONE EDITOR UI                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  • Draw polygons directly on live video feed                        │    │
│  │  • Click to add points, right-click to undo                         │    │
│  │  • Configure zone type and rules                                    │    │
│  │  • Test zone with live detections                                   │    │
│  │  • Edit/delete existing zones                                       │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.4 Natural Language Chat Interface

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    NETRA CHAT - NATURAL LANGUAGE INTERFACE                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  HOW IT WORKS                                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  ┌─────────────────┐                                                │    │
│  │  │   User Query    │  "Who entered the lobby in the last hour?"    │    │
│  │  └────────┬────────┘                                                │    │
│  │           │                                                          │    │
│  │           ▼                                                          │    │
│  │  ┌─────────────────┐                                                │    │
│  │  │   Embedding     │  Convert query to 384-dim vector               │    │
│  │  │  (nomic-embed)  │                                                │    │
│  │  └────────┬────────┘                                                │    │
│  │           │                                                          │    │
│  │           ▼                                                          │    │
│  │  ┌─────────────────┐                                                │    │
│  │  │   ChromaDB      │  Retrieve relevant events (RAG)                │    │
│  │  │   Retrieval     │  k=10 most similar event descriptions          │    │
│  │  └────────┬────────┘                                                │    │
│  │           │                                                          │    │
│  │           ▼                                                          │    │
│  │  ┌─────────────────┐                                                │    │
│  │  │   LLM (Llama)   │  Generate human-readable answer                │    │
│  │  │   + Context     │  with retrieved event context                  │    │
│  │  └────────┬────────┘                                                │    │
│  │           │                                                          │    │
│  │           ▼                                                          │    │
│  │  ┌─────────────────┐                                                │    │
│  │  │   Response      │  "3 people entered the lobby:                  │    │
│  │  │                 │   - John Doe at 14:30 (recognized)             │    │
│  │  │                 │   - Unknown person at 14:45                    │    │
│  │  │                 │   - Jane Smith at 15:10 (recognized)"          │    │
│  │  └─────────────────┘                                                │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ⚠️  IMPORTANT: WHAT CHAT CAN AND CANNOT DO                                │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  ✅ CHAT CAN DO (Queries EVENT DATA):                               │    │
│  │     • "Who entered the building today?"                             │    │
│  │     • "Any zone violations in the last hour?"                       │    │
│  │     • "Show me John Doe's timeline"                                 │    │
│  │     • "How many people are in the lobby right now?"                 │    │
│  │     • "Generate a daily security report"                            │    │
│  │     • Real-time alerts via SSE streaming                            │    │
│  │                                                                      │    │
│  │  ❌ CHAT CANNOT DO (Would require video-to-LLM):                    │    │
│  │     • "What color shirt is that person wearing?"                    │    │
│  │     • "Describe what you see in camera 2 right now"                 │    │
│  │     • Direct frame-by-frame LLM analysis                            │    │
│  │     (Too resource intensive for real-time)                          │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  EXAMPLE QUERIES                                                            │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  REAL-TIME QUERIES:                                                  │    │
│  │  • "What's happening on camera 2 right now?"                        │    │
│  │    → Returns active tracks and their status                         │    │
│  │                                                                      │    │
│  │  • "Any alerts in the last 5 minutes?"                              │    │
│  │    → Returns recent zone violations, anomalies                      │    │
│  │                                                                      │    │
│  │  HISTORICAL QUERIES:                                                 │    │
│  │  • "Who accessed the server room today?"                            │    │
│  │    → Returns all zone_violation events for server room              │    │
│  │                                                                      │    │
│  │  • "When did the delivery arrive?"                                  │    │
│  │    → Searches for truck/van track_entry events                      │    │
│  │                                                                      │    │
│  │  ANALYTICS QUERIES:                                                  │    │
│  │  • "How busy was the entrance yesterday?"                           │    │
│  │    → Returns counting zone statistics                               │    │
│  │                                                                      │    │
│  │  • "Generate a weekly security summary"                             │    │
│  │    → LLM generates formatted report from events                     │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  MCP TOOLS (Model Context Protocol)                                         │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  LLM can use these tools to query the system:                       │    │
│  │                                                                      │    │
│  │  • netra_search_events    - Search events by criteria               │    │
│  │  • netra_get_camera_status - Get current camera status              │    │
│  │  • netra_person_timeline  - Get person's movement history           │    │
│  │  • netra_zone_analytics   - Get zone statistics                     │    │
│  │  • netra_generate_report  - Generate formatted reports              │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.5 Severity Levels

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        EVENT SEVERITY LEVELS                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  SEVERITY SCALE (1-10)                                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  INFORMATIONAL (1-3) 🟢                                              │    │
│  │  ┌────────────────────┬────────────────────────────────────────┐   │    │
│  │  │ Level 2: detection │ Initial detection of new track          │   │    │
│  │  │ Level 3: state_chg │ Identity or posture change              │   │    │
│  │  │ Level 3: zone_exit │ Normal exit from zone                   │   │    │
│  │  └────────────────────┴────────────────────────────────────────┘   │    │
│  │                                                                      │    │
│  │  WARNING (4-6) 🟠                                                    │    │
│  │  ┌────────────────────┬────────────────────────────────────────┐   │    │
│  │  │ Level 4: zone_entry│ Entry into any monitored zone          │   │    │
│  │  │ Level 5: loitering │ Exceeded loitering threshold           │   │    │
│  │  │ Level 5: unknown   │ Unknown face detected                   │   │    │
│  │  └────────────────────┴────────────────────────────────────────┘   │    │
│  │                                                                      │    │
│  │  CRITICAL (7-10) 🔴                                                  │    │
│  │  ┌────────────────────┬────────────────────────────────────────┐   │    │
│  │  │ Level 8: anomaly   │ Fall detected, extended stationary     │   │    │
│  │  │ Level 9: restricted│ Entry into restricted zone             │   │    │
│  │  └────────────────────┴────────────────────────────────────────┘   │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ALERT ROUTING BY SEVERITY                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Severity 1-3:  Log only, no notification                           │    │
│  │  Severity 4-6:  Dashboard notification + optional email             │    │
│  │  Severity 7-10: Dashboard + Email + Audio alert + Push notification │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Technology Stack

### 7.1 AI/ML Components

| Component | Technology | Size | Purpose |
|-----------|------------|------|---------|
| Object Detection | **YOLOv8n** | 6 MB | Real-time detection (80 classes) |
| Object Tracking | **ByteTrack** | Built-in | Persistent ID tracking (in supervision lib) |
| Face Recognition | **InsightFace buffalo_l** | 100 MB | Face detection & embedding |
| Face Index | **FAISS** | Dynamic | Fast similarity search (512-dim) |
| Pose Detection | **MediaPipe Pose** | 10 MB | Posture & fall detection |
| LLM (Demo) | **Groq API** (Llama 3) | Cloud | Fast, free tier for demo |
| LLM (Prod) | **Llama 3.2 (3B)** via Ollama | 2 GB | Local, private deployment |
| Embeddings | **nomic-embed-text** | 300 MB | Semantic search |

**Total AI Model Size: ~2.5 GB** (including LLM)

### 7.2 Backend Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| API Framework | **FastAPI** (Python 3.10+) | REST API + SSE streaming |
| Process Model | **Multi-process** (subprocess per camera) | Parallel processing |
| Task Queue | **Celery + Redis** | Background jobs |
| Authentication | **JWT** | Secure access |

### 7.3 Data Storage

| Component | Technology | Purpose |
|-----------|------------|---------|
| Event Store | **OpenSearch** | Full-text search + analytics |
| Vector Store | **ChromaDB** | Semantic search for RAG |
| Object Storage | **MinIO** | Video clips, face images |
| Config Store | **SQLite** | Local configuration |
| Backup | **JSONL** | Event log backup |
| Cache | **Redis** | Session, real-time data |

### 7.4 Frontend Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Framework | **React + JSX** | Modern UI |
| Styling | **Tailwind CSS + shadcn/ui** | Rapid development |
| State | **Zustand** | State management |
| Streaming | **SSE (EventSource)** | Real-time updates |

---

## 8. Hardware Requirements

### 8.1 Development/Demo Setup

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | Intel i5 / Ryzen 5 | Intel i7 / Ryzen 7 |
| RAM | 16 GB | 32 GB |
| GPU | Not required | GTX 1660 (6GB VRAM) |
| Storage | 50 GB SSD | 100 GB SSD |
| Cameras | 1-2 | 2-4 |

**Demo Camera Setup (2 Cameras):**
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DEMO CAMERA CONFIGURATION                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Camera 1: Phone (IP Webcam App)                                            │
│  ├── Android: IP Webcam app → http://192.168.x.x:8080/video                │
│  ├── iPhone: EpocCam / iVCam                                                │
│  └── Connect via WiFi (same network)                                        │
│                                                                              │
│  Camera 2: USB Webcam / Second Phone                                        │
│  ├── USB: /dev/video0 or device index 0                                     │
│  └── Phone: Another IP Webcam instance                                      │
│                                                                              │
│  Architecture: Separate Process per Camera                                  │
│  ┌─────────────────┐    ┌─────────────────┐                                │
│  │ Camera 1 Process│    │ Camera 2 Process│                                │
│  │ YOLOv8 (~500MB) │    │ YOLOv8 (~500MB) │                                │
│  │ ByteTrack       │    │ ByteTrack       │                                │
│  │ Port: 5001      │    │ Port: 5002      │                                │
│  └─────────────────┘    └─────────────────┘                                │
│                                                                              │
│  Total VRAM: ~1GB (manageable on most GPUs)                                 │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 8.2 Performance Expectations

| Configuration | Detection FPS | Combined FPS | Max Cameras |
|---------------|---------------|--------------|-------------|
| CPU only (i7) | ~15 FPS | 5-10 FPS | 1-2 |
| GPU (RTX 3060) | ~60 FPS | 20-30 FPS | 2-4 |
| GPU (RTX 4080) | ~100 FPS | 40-60 FPS | 4-6 |

**Note:** Real-time (30 FPS) requires GPU acceleration.

---

## 9. Project Scope

### 9.1 In Scope (MVP)

- [x] Real-time object detection (80 COCO classes)
- [x] Persistent object tracking with ByteTrack (via supervision)
- [x] Face recognition (registration + identification)
- [x] Zone management (restricted, loitering, counting)
- [x] Track-based event storage (99.5% reduction)
- [x] Natural language queries via LLM
- [x] Real-time dashboard with live feeds
- [x] SSE event streaming
- [x] Basic RBAC (Admin, Moderator)
- [x] 4-6 camera support (with GPU)

### 9.2 Out of Scope (Future Work)

- [ ] Multi-site deployment
- [ ] Custom object training
- [ ] License plate recognition (ALPR)
- [ ] Audio analysis
- [ ] Behavior prediction
- [ ] Cloud deployment (AWS/GCP)
- [ ] Mobile application
- [ ] Blockchain audit trail

### 9.3 Known Limitations

| Limitation | Impact | Mitigation |
|------------|--------|------------|
| 80 classes only | Cannot detect custom objects | Document as POC limitation |
| ID switching | Tracker may reassign IDs | ByteTrack handles this well |
| Face quality | Poor lighting affects accuracy | Quality threshold (0.60) |
| LLM latency | 2-5 second response time | Acceptable for queries |
| CPU performance | 5-10 FPS on CPU | GPU recommended for demo |
| Camera limit | 4-6 max with current hardware | Scale with better hardware |

---

## 10. Implementation Timeline

### 12-Week Development Plan

| Week | Phase | Deliverables |
|------|-------|--------------|
| **1-2** | Core AI Pipeline | YOLOv8 + ByteTrack integration, track state manager |
| **3-4** | Face & Zone | InsightFace + FAISS, zone checker, MediaPipe pose |
| **5-6** | Backend API | FastAPI, camera management, multi-process architecture |
| **7** | Data Storage | OpenSearch, MinIO, ChromaDB setup |
| **8-9** | Frontend | React dashboard, live feeds, zone editor |
| **10** | LLM Integration | Ollama, RAG pipeline, chat interface |
| **11-12** | Polish | Auth, testing, documentation, demo prep |

---

## 11. Expected Outcomes

### 11.1 Deliverables

**Software:**
- Backend API server (FastAPI)
- Frontend dashboard (React)
- AI processing pipeline
- LLM chat interface
- Docker deployment package

**Documentation:**
- System architecture document
- API documentation (OpenAPI)
- User manual
- Deployment guide

### 11.2 Success Metrics

| Metric | Target |
|--------|--------|
| Detection Accuracy | >90% mAP |
| Tracking Stability | <10% ID switches |
| Face Recognition | >85% accuracy |
| Storage Reduction | >95% vs raw video |
| Query Response | <5 seconds |
| Zone Alert Latency | <500ms |

---

## 12. Academic Contribution

This project demonstrates mastery of:

- **Full-Stack Development**: FastAPI, React, OpenSearch
- **AI/ML Engineering**: YOLOv8, ByteTrack (supervision), InsightFace, LLM
- **System Architecture**: Multi-process, real-time streaming
- **Cutting-Edge Technologies**: MCP, RAG, vector databases
- **Security Awareness**: Zone-based alerts, RBAC

---

## 13. Conclusion

**Netra.AI** transforms passive surveillance into an intelligent security assistant by combining:

1. **State-of-the-art AI** (YOLOv8 + ByteTrack + InsightFace)
2. **Innovative storage** (99.5% reduction with track-based approach)
3. **Natural language interface** (LLM + RAG)
4. **Proactive security** (Zone alerts + anomaly detection)

This system addresses real-world challenges in the **$50B+ surveillance market** while demonstrating production-ready engineering practices.

---

## 14. References

1. YOLOv8: Ultralytics Object Detection
2. ByteTrack: Simple, Online and Realtime Tracking
3. InsightFace: 2D and 3D Face Analysis Project
4. OpenSearch Documentation
5. LangChain RAG Documentation
6. Model Context Protocol (MCP) - Anthropic

---

## 15. Approval & Sign-Off

**Student Declaration:**

I hereby declare that the project titled **"Netra.AI (नेत्र.AI): Intelligent Surveillance System"** is my original work.

**Student Name:** ___________________
**Roll Number:** ___________________
**Date:** ___________________
**Signature:** ___________________

---

**Project Guide Approval:**

**Name:** ___________________
**Designation:** ___________________
**Date:** ___________________
**Signature:** ___________________

---

**Head of Department Approval:**

**Name:** ___________________
**Date:** ___________________
**Signature:** ___________________

---

*Netra.AI (नेत्र.AI) - Intelligent Eyes for Modern Security*

**Version:** 2.0
**Last Updated:** January 2026