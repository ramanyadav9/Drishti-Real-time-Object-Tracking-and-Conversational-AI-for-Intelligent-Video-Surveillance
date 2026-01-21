# Netra.AI (नेत्र.AI) - Final Project Specification
## AI-Powered Smart Surveillance System - Combined Implementation Guide

**Version:** 2.0 (Combined Specification)
**Date:** January 2026
**Project Type:** Final Year Project - AI + Computer Vision + Real-time Surveillance
**Code Name:** Netra (The Eye)

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [System Architecture](#2-system-architecture)
3. [Component Breakdown](#3-component-breakdown)
4. [AI/ML Pipeline](#4-aiml-pipeline)
5. [Surveillance Features (From App-V10)](#5-surveillance-features-from-app-v10)
6. [Data Layer Architecture](#6-data-layer-architecture)
7. [LLM & RAG Integration](#7-llm--rag-integration)
8. [API Specifications](#8-api-specifications)
9. [Frontend Architecture](#9-frontend-architecture)
10. [Project Structure](#10-project-structure)
11. [Implementation Phases](#11-implementation-phases)
12. [Configuration & Deployment](#12-configuration--deployment)

---

## 1. Project Overview

### 1.1 Executive Summary

**Netra.AI (नेत्र.AI)** - meaning "The Eye" in Sanskrit - is an AI-powered smart surveillance system that combines:

- **Real-time Detection & Tracking** (YOLOv8 + ByteTrack)
- **Face Recognition** (InsightFace + FAISS) - *from App-V10*
- **Zone-based Security Alerts** (Restricted/Loitering zones) - *from App-V10*
- **Posture Detection** (MediaPipe) - *from App-V10*
- **Track-based Efficient Storage** (99.5% reduction) - *Netra innovation*
- **Natural Language Querying** (LLM + RAG) - *Netra innovation*
- **MCP Tool Integration** - *Netra innovation*

### 1.2 Key Features Matrix

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA.AI FEATURE MATRIX                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  DETECTION & TRACKING                    FACE RECOGNITION                   │
│  ┌─────────────────────┐                 ┌─────────────────────┐            │
│  │ ✓ YOLOv8n (6MB)     │                 │ ✓ InsightFace       │            │
│  │ ✓ 80 COCO Classes   │                 │ ✓ buffalo_l model   │            │
│  │ ✓ ByteTrack (built-in)│               │ ✓ FAISS 512-dim     │            │
│  │ ✓ Persistent IDs    │                 │ ✓ Known/Unknown     │            │
│  │ ✓ Motion Vectors    │                 │ ✓ Face Registration │            │
│  └─────────────────────┘                 └─────────────────────┘            │
│                                                                              │
│  ZONE MANAGEMENT                         ANOMALY DETECTION                  │
│  ┌─────────────────────┐                 ┌─────────────────────┐            │
│  │ ✓ Restricted Zones  │                 │ ✓ Loitering (>N sec)│            │
│  │ ✓ Loitering Zones   │                 │ ✓ Stationary Object │            │
│  │ ✓ Counting Zones    │                 │ ✓ Crowd Detection   │            │
│  │ ✓ Polygon Drawing   │                 │ ✓ Zone Violations   │            │
│  │ ✓ Time-based Rules  │                 │ ✓ Posture Anomalies │            │
│  └─────────────────────┘                 └─────────────────────┘            │
│                                                                              │
│  INTELLIGENT STORAGE                     LLM INTEGRATION                    │
│  ┌─────────────────────┐                 ┌─────────────────────┐            │
│  │ ✓ Track Entry/Exit  │                 │ ✓ Ollama (Local)    │            │
│  │ ✓ Periodic Snapshots│                 │ ✓ RAG Pipeline      │            │
│  │ ✓ Event-based Logs  │                 │ ✓ Natural Language  │            │
│  │ ✓ OpenSearch Index  │                 │ ✓ MCP Tools         │            │
│  │ ✓ 99.5% Reduction   │                 │ ✓ Report Generation │            │
│  └─────────────────────┘                 └─────────────────────┘            │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 What Netra.AI Solves

| Problem | Traditional CCTV | Netra.AI Solution |
|---------|-----------------|-------------------|
| Storage bloat | 1TB/camera/month | ~5GB/camera/month (track-based) |
| Manual review | Hours of footage | Natural language search |
| Delayed alerts | Post-incident | Real-time zone violations |
| Identity management | None | Face recognition + tracking |
| Context awareness | Motion only | AI-powered event understanding |

### 1.4 Improvements from App-V10

| App-V10 Feature | Netra.AI Enhancement |
|-----------------|----------------------|
| YOLOv8 + ByteTrack | Same (proven, built-in tracking) |
| SQLite storage | OpenSearch (scalable search) |
| Flask backend | FastAPI (async, faster) |
| Embedded HTML | React dashboard (modern UI) |
| No LLM | Full LLM + RAG integration |
| JSONL only | Track-based + JSONL backup |

---

## 2. System Architecture

### 2.0 Architecture Options

Netra.AI supports two deployment architectures:

**Option A: Monolithic (Single Backend)** - Simpler, all-in-one
**Option B: Microservice (Recommended)** - Team-friendly, scalable

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MICROSERVICE ARCHITECTURE (RECOMMENDED)                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────────────┐       ┌────────────────────────────────┐              │
│  │     Frontend     │ REST  │        Main Backend            │              │
│  │   (React + JSX)  │──────▶│         (Port 8000)            │              │
│  │    Port: 3000    │       │                                │              │
│  └──────────────────┘       │  ┌──────────────────────────┐  │              │
│                             │  │  API Endpoints           │  │              │
│                             │  │  • /cameras              │  │              │
│                             │  │  • /events               │  │              │
│                             │  │  • /zones                │  │              │
│                             │  │  • /faces                │  │              │
│                             │  │  • /chat ────────────────┼──┼───┐          │
│                             │  └──────────────────────────┘  │   │          │
│                             │                                │   │          │
│                             │  ┌──────────────────────────┐  │   │ Internal │
│                             │  │  AI Pipeline             │  │   │  REST    │
│                             │  │  • YOLOv8 + ByteTrack    │  │   │          │
│                             │  │  • Face Recognition      │  │   │          │
│                             │  │  • Zone Checker          │  │   │          │
│                             │  └──────────────────────────┘  │   │          │
│                             └────────────────────────────────┘   │          │
│                                           │                      │          │
│                                           │ Events               ▼          │
│                                           │         ┌────────────────────┐  │
│                                           │         │ Intelligence       │  │
│                             ┌─────────────▼─────┐   │ Service (8001)     │  │
│                             │  Data Stores      │   │                    │  │
│                             │  • OpenSearch     │◀──│ • LLM (Groq/Ollama)│  │
│                             │  • ChromaDB       │   │ • RAG Pipeline     │  │
│                             │  • MinIO          │   │ • Report Generator │  │
│                             │  • SQLite         │   │ • MCP Tools        │  │
│                             └───────────────────┘   └────────────────────┘  │
│                                                                              │
│  BENEFITS:                                                                  │
│  ✓ Team members work independently on different services                   │
│  ✓ Intelligence service can scale separately (GPU-heavy)                   │
│  ✓ Easy to swap LLM providers (Groq API ↔ Ollama)                         │
│  ✓ Frontend talks to single backend (simpler integration)                  │
│  ✓ Services can be deployed on different machines                          │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.1 Monolithic Architecture (Reference)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           NETRA.AI SYSTEM ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                              PRESENTATION LAYER                              │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                     NETRA DASHBOARD (React + JSX)                      │  │
│  │                                                                        │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │  │
│  │  │  Live Feeds  │  │    Zone      │  │   Events &   │  │  Netra    │ │  │
│  │  │  Camera Grid │  │   Editor     │  │   Timeline   │  │   Chat    │ │  │
│  │  │  + Overlays  │  │   (Draw)     │  │   History    │  │   (LLM)   │ │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └───────────┘ │  │
│  │                                                                        │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │  │
│  │  │    Face      │  │   Alerts     │  │  Analytics   │  │  Settings │ │  │
│  │  │   Manager    │  │   Panel      │  │   Reports    │  │  & RBAC   │ │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └───────────┘ │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                      │                                       │
│                          SSE (Events) │ REST API │ WebSocket (future)        │
│                                      ▼                                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                              APPLICATION LAYER                               │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                     NETRA API SERVER (FastAPI)                        │  │
│  │                                                                        │  │
│  │  ┌─────────────────────────────────────────────────────────────────┐  │  │
│  │  │                    API ENDPOINTS                                 │  │  │
│  │  │                                                                  │  │  │
│  │  │  /api/netra/cameras/*     - Camera CRUD & Control               │  │  │
│  │  │  /api/netra/events/*      - Event Search & Retrieval            │  │  │
│  │  │  /api/netra/zones/*       - Zone Management                     │  │  │
│  │  │  /api/netra/faces/*       - Face Registration & Search          │  │  │
│  │  │  /api/netra/chat/*        - LLM Query Interface                 │  │  │
│  │  │  /api/netra/analytics/*   - Reports & Statistics                │  │  │
│  │  │  /api/netra/auth/*        - Authentication & RBAC               │  │  │
│  │  │                                                                  │  │  │
│  │  └─────────────────────────────────────────────────────────────────┘  │  │
│  │                                                                        │  │
│  │  ┌────────────────────┐  ┌────────────────────┐  ┌─────────────────┐ │  │
│  │  │ Camera Process     │  │  Event Stream      │  │  Background     │ │  │
│  │  │ Manager            │  │  Manager (SSE)     │  │  Workers        │ │  │
│  │  │ (subprocess/cam)   │  │                    │  │  (Celery)       │ │  │
│  │  └────────────────────┘  └────────────────────┘  └─────────────────┘ │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                      │                                       │
│               ┌──────────────────────┼──────────────────────┐               │
│               │                      │                      │               │
│               ▼                      ▼                      ▼               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                AI/ML LAYER                                   │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │              NETRA AI PROCESSOR (Per Camera Subprocess)              │    │
│  │                                                                      │    │
│  │   ┌─────────────┐    ┌─────────────┐    ┌─────────────────────────┐│    │
│  │   │  YOLOv8n    │───▶│  ByteTrack  │───▶│   Track State Manager   ││    │
│  │   │  Detector   │    │  (built-in) │    │   (Entry/Exit/Snapshot) ││    │
│  │   └─────────────┘    └─────────────┘    └─────────────────────────┘│    │
│  │         │                  │                        │               │    │
│  │         ▼                  ▼                        ▼               │    │
│  │   ┌─────────────┐    ┌─────────────┐    ┌─────────────────────────┐│    │
│  │   │ InsightFace │    │  MediaPipe  │    │    Zone Violation       ││    │
│  │   │ + FAISS     │    │  Posture    │    │    Detector             ││    │
│  │   └─────────────┘    └─────────────┘    └─────────────────────────┘│    │
│  │         │                  │                        │               │    │
│  │         └──────────────────┴────────────────────────┘               │    │
│  │                            │                                         │    │
│  │                            ▼                                         │    │
│  │              ┌─────────────────────────────┐                         │    │
│  │              │    Netra Event Generator    │                         │    │
│  │              │  + Natural Language Desc    │                         │    │
│  │              └─────────────────────────────┘                         │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                              MCP & LLM LAYER                                 │
│                                                                              │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌────────────────────┐  │
│  │   NETRA MCP SERVER  │  │   LLM SERVICE       │  │   RAG PIPELINE     │  │
│  │                     │  │                     │  │                    │  │
│  │  Tools:             │  │  Demo: Groq API     │  │  ┌──────────────┐ │  │
│  │  - search_events    │◀─│  (Llama 3, fast)    │◀─│  │ ChromaDB     │ │  │
│  │  - get_camera_status│  │                     │  │  │ Embeddings   │ │  │
│  │  - person_timeline  │  │  Prod: Ollama       │  │  └──────────────┘ │  │
│  │  - zone_analytics   │  │  (Llama 3.2 local)  │  │         │        │  │
│  │  - generate_report  │  │                     │  │  ┌──────────────┐ │  │
│  │                     │  │  Embedding: nomic   │──│─▶│ Retriever    │ │  │
│  └─────────────────────┘  └─────────────────────┘  │  └──────────────┘ │  │
│                                                     └────────────────────┘  │
├─────────────────────────────────────────────────────────────────────────────┤
│                               DATA LAYER                                     │
│                                                                              │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌────────┐ │
│  │   OPENSEARCH    │  │    CHROMADB     │  │     MINIO       │  │ REDIS  │ │
│  │                 │  │                 │  │                 │  │        │ │
│  │ netra_events    │  │ event_vectors   │  │ camera-buckets  │  │ Cache  │ │
│  │ netra_tracks    │  │ face_vectors    │  │ video-clips     │  │ Session│ │
│  │ netra_cameras   │  │                 │  │ snapshots       │  │ Queue  │ │
│  │ netra_zones     │  │                 │  │                 │  │        │ │
│  │ netra_faces     │  │                 │  │                 │  │        │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └────────┘ │
│           │                                         │                       │
│           └────────────────────┬────────────────────┘                       │
│                                ▼                                            │
│                    ┌─────────────────────┐                                  │
│                    │  SQLite (Config)    │                                  │
│                    │  + JSONL (Backup)   │                                  │
│                    └─────────────────────┘                                  │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                               INPUT LAYER                                    │
│                                                                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │  RTSP Cam   │  │  USB Webcam │  │  IP Camera  │  │  Video File │        │
│  │  (NVR/DVR)  │  │  (Local)    │  │  (HTTP)     │  │  (Testing)  │        │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘        │
│         │                │                │                │                │
│         └────────────────┴────────────────┴────────────────┘                │
│                          NETRA INPUT MANAGER                                │
│                         (Auto-reconnect, Health Check)                      │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Multi-Process Architecture (From App-V10)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     NETRA MULTI-PROCESS ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                          MAIN PROCESS (FastAPI)                             │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                                                                        │  │
│  │   ┌──────────────────────────────────────────────────────────────┐   │  │
│  │   │                  Camera Process Manager                       │   │  │
│  │   │                                                               │   │  │
│  │   │   camera_processes = {                                        │   │  │
│  │   │     "cam_01": {"process": Popen, "port": 5001, "status": "ok"}│   │  │
│  │   │     "cam_02": {"process": Popen, "port": 5002, "status": "ok"}│   │  │
│  │   │     "cam_03": {"process": Popen, "port": 5003, "status": "ok"}│   │  │
│  │   │   }                                                           │   │  │
│  │   │                                                               │   │  │
│  │   │   Functions:                                                  │   │  │
│  │   │   - start_camera(camera_id, config)                          │   │  │
│  │   │   - stop_camera(camera_id)                                   │   │  │
│  │   │   - restart_camera(camera_id)                                │   │  │
│  │   │   - health_check_all()                                       │   │  │
│  │   └──────────────────────────────────────────────────────────────┘   │  │
│  │                                                                        │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                      │                                       │
│            ┌─────────────────────────┼─────────────────────────┐            │
│            │                         │                         │            │
│            ▼                         ▼                         ▼            │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐ │
│  │  SUBPROCESS: cam_01 │  │  SUBPROCESS: cam_02 │  │  SUBPROCESS: cam_03 │ │
│  │  (netra_processor)  │  │  (netra_processor)  │  │  (netra_processor)  │ │
│  │                     │  │                     │  │                     │ │
│  │  Port: 5001         │  │  Port: 5002         │  │  Port: 5003         │ │
│  │  Source: rtsp://... │  │  Source: /dev/video0│  │  Source: file.mp4   │ │
│  │                     │  │                     │  │                     │ │
│  │  ┌───────────────┐  │  │  ┌───────────────┐  │  │  ┌───────────────┐  │ │
│  │  │ YOLOv8 (own)  │  │  │  │ YOLOv8 (own)  │  │  │  │ YOLOv8 (own)  │  │ │
│  │  │ ByteTrack     │  │  │  │ ByteTrack     │  │  │  │ ByteTrack     │  │ │
│  │  │ InsightFace   │  │  │  │ InsightFace   │  │  │  │ InsightFace   │  │ │
│  │  │ (shared FAISS)│  │  │  │ (shared FAISS)│  │  │  │ (shared FAISS)│  │ │
│  │  └───────────────┘  │  │  └───────────────┘  │  │  └───────────────┘  │ │
│  │                     │  │                     │  │                     │ │
│  │  Outputs:           │  │  Outputs:           │  │  Outputs:           │ │
│  │  - /video_feed      │  │  - /video_feed      │  │  - /video_feed      │ │
│  │  - /events (SSE)    │  │  - /events (SSE)    │  │  - /events (SSE)    │ │
│  │  - /status          │  │  - /status          │  │  - /status          │ │
│  └─────────────────────┘  └─────────────────────┘  └─────────────────────┘ │
│            │                         │                         │            │
│            └─────────────────────────┼─────────────────────────┘            │
│                                      │                                       │
│                                      ▼                                       │
│                    ┌─────────────────────────────────┐                      │
│                    │     Event Aggregator Service    │                      │
│                    │  (Collects events from all cams)│                      │
│                    │  → OpenSearch / ChromaDB / SSE  │                      │
│                    └─────────────────────────────────┘                      │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Data Flow Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA DATA FLOW PIPELINE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  STAGE 1: FRAME CAPTURE                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Video Source → Frame Extractor → Frame Queue → Preprocessor        │    │
│  │                                                                      │    │
│  │  Output: RGB Frame (640x480 or higher)                              │    │
│  │  Rate: 30 FPS capture, process every Nth frame                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 2: OBJECT DETECTION (YOLOv8)                                         │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Input: Preprocessed Frame                                          │    │
│  │  Model: YOLOv8n.pt (with built-in tracking)                        │    │
│  │                                                                      │    │
│  │  Output per detection:                                              │    │
│  │  {                                                                   │    │
│  │    "bbox": {"x1": 100, "y1": 50, "x2": 200, "y2": 400},            │    │
│  │    "class_name": "person",                                          │    │
│  │    "class_id": 0,                                                   │    │
│  │    "confidence": 0.92                                               │    │
│  │  }                                                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 3: OBJECT TRACKING (ByteTrack)                                       │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Input: Detections from YOLO                                        │    │
│  │  Algorithm: ByteTrack (built into ultralytics/supervision)         │    │
│  │                                                                      │    │
│  │  Output per track:                                                  │    │
│  │  {                                                                   │    │
│  │    "track_id": "42",          // Persistent across frames          │    │
│  │    "bbox": {...},                                                   │    │
│  │    "class_name": "person",                                          │    │
│  │    "confidence": 0.92,                                              │    │
│  │    "velocity": {"x": 2.5, "y": 0.3},                               │    │
│  │    "age": 150,                 // Frames since first seen          │    │
│  │    "time_since_update": 0      // Frames since last detection      │    │
│  │  }                                                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                    ┌─────────────────┴─────────────────┐                    │
│                    │                                   │                    │
│                    ▼                                   ▼                    │
│  STAGE 4a: FACE RECOGNITION                STAGE 4b: POSTURE DETECTION     │
│  ┌──────────────────────────────┐         ┌──────────────────────────────┐ │
│  │  (Only for class="person")   │         │  (Only for class="person")   │ │
│  │                              │         │                              │ │
│  │  Model: InsightFace buffalo_l│         │  Model: MediaPipe Pose      │ │
│  │  Index: FAISS (512-dim)      │         │                              │ │
│  │                              │         │  Output:                     │ │
│  │  Output:                     │         │  {                           │ │
│  │  {                           │         │    "posture": "standing",    │ │
│  │    "face_detected": true,    │         │    "landmarks": [...],       │ │
│  │    "face_id": "face_john_01",│         │    "confidence": 0.85        │ │
│  │    "name": "John Doe",       │         │  }                           │ │
│  │    "similarity": 0.87,       │         │                              │ │
│  │    "is_known": true          │         │  Postures:                   │ │
│  │  }                           │         │  - standing, sitting         │ │
│  │                              │         │  - walking, running          │ │
│  │  If unknown:                 │         │  - fallen (anomaly)          │ │
│  │  {                           │         │                              │ │
│  │    "face_detected": true,    │         │                              │ │
│  │    "face_id": null,          │         │                              │ │
│  │    "is_known": false         │         │                              │ │
│  │  }                           │         │                              │ │
│  └──────────────────────────────┘         └──────────────────────────────┘ │
│                    │                                   │                    │
│                    └─────────────────┬─────────────────┘                    │
│                                      ▼                                       │
│  STAGE 5: ZONE CHECKING                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  For each track, check against all defined zones:                   │    │
│  │                                                                      │    │
│  │  Zone Types:                                                        │    │
│  │  ┌─────────────────────────────────────────────────────────────┐   │    │
│  │  │ RESTRICTED: Immediate alert on any entry                    │   │    │
│  │  │ LOITERING:  Alert after threshold time (e.g., 30 seconds)  │   │    │
│  │  │ COUNTING:   Track entry/exit counts for analytics          │   │    │
│  │  └─────────────────────────────────────────────────────────────┘   │    │
│  │                                                                      │    │
│  │  Algorithm: Point-in-polygon (track center vs zone polygon)        │    │
│  │                                                                      │    │
│  │  Output:                                                            │    │
│  │  {                                                                   │    │
│  │    "in_zone": true,                                                 │    │
│  │    "zone_id": "zone_server_room",                                   │    │
│  │    "zone_type": "restricted",                                       │    │
│  │    "time_in_zone": 5.2,         // seconds                         │    │
│  │    "is_violation": true                                             │    │
│  │  }                                                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 6: EVENT GENERATION                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  Track State Manager decides what events to generate:               │    │
│  │                                                                      │    │
│  │  ┌───────────────────────────────────────────────────────────────┐ │    │
│  │  │ EVENT TYPES & TRIGGERS                                        │ │    │
│  │  ├───────────────────────────────────────────────────────────────┤ │    │
│  │  │ track_entry      │ New track_id first confirmed               │ │    │
│  │  │ track_exit       │ Track missing for >1 second                │ │    │
│  │  │ track_snapshot   │ Every 10 seconds for long tracks           │ │    │
│  │  │ zone_violation   │ Entry into restricted zone                 │ │    │
│  │  │ loitering        │ Exceeded time in loitering zone            │ │    │
│  │  │ face_recognized  │ Known face identified                      │ │    │
│  │  │ face_unknown     │ Unknown face detected                      │ │    │
│  │  │ anomaly          │ Unusual behavior (stationary, fallen)      │ │    │
│  │  └───────────────────────────────────────────────────────────────┘ │    │
│  │                                                                      │    │
│  │  NOT stored per-frame:                                              │    │
│  │  - Continuous tracking data (only events matter)                   │    │
│  │  - Every detection (only track lifecycle events)                   │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 7: NATURAL LANGUAGE DESCRIPTION                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Each event gets a human-readable description:                      │    │
│  │                                                                      │    │
│  │  Examples:                                                          │    │
│  │  - "John Doe entered the lobby at 14:30 through the main entrance" │    │
│  │  - "Unknown person detected in server room (RESTRICTED ZONE)"      │    │
│  │  - "Person has been loitering in parking lot for 45 seconds"       │    │
│  │  - "Person fell down near exit door at 15:22"                      │    │
│  │                                                                      │    │
│  │  These descriptions enable natural language search via LLM/RAG     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 8: STORAGE & STREAMING                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                      │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌───────────┐  │    │
│  │  │ OpenSearch  │  │  ChromaDB   │  │   MinIO     │  │   SSE     │  │    │
│  │  │             │  │             │  │             │  │  Stream   │  │    │
│  │  │ Full event  │  │ Event       │  │ Video clips │  │           │  │    │
│  │  │ document    │  │ embedding   │  │ Face images │  │ Real-time │  │    │
│  │  │ (searchable)│  │ (semantic)  │  │ Snapshots   │  │ to UI     │  │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │    │
│  │         │                │                │               │        │    │
│  │         └────────────────┴────────────────┴───────────────┘        │    │
│  │                                   │                                 │    │
│  │                                   ▼                                 │    │
│  │                    ┌─────────────────────────┐                      │    │
│  │                    │  JSONL Backup (Local)   │                      │    │
│  │                    │  + SQLite Config        │                      │    │
│  │                    └─────────────────────────┘                      │    │
│  │                                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Component Breakdown

### 3.1 Netra AI Processor

The core AI processing module that runs in each camera subprocess.

```python
# netra/ai/netra_processor.py

class NetraProcessor:
    """
    Main AI processor for each camera.
    Combines detection, tracking, face recognition, and event generation.
    """

    def __init__(self, camera_config: dict):
        self.camera_id = camera_config['camera_id']
        self.camera_name = camera_config['name']
        self.source = camera_config['source']

        # AI Models
        self.detector = YOLO('yolov8n.pt')
        self.tracker = sv.ByteTrack()  # supervision library
        self.face_recognizer = FaceRecognizer(threshold=0.50)
        self.pose_detector = PoseDetector()

        # State Management
        self.track_states = {}  # track_id -> TrackState
        self.zones = []         # List of Zone objects

        # Event Queue
        self.event_queue = Queue()

    def process_frame(self, frame: np.ndarray, frame_id: int, timestamp: float):
        """Process single frame through entire pipeline"""

        # Stage 2: Detection
        detections = self.detector.detect(frame)

        # Stage 3: Tracking
        tracks = self.tracker.update(detections, frame)

        # Stage 4-7: Process each track
        for track in tracks:
            self._process_track(track, frame, frame_id, timestamp)

        # Check for exited tracks
        self._check_exited_tracks(tracks, timestamp, frame_id)

        return tracks

    def _process_track(self, track, frame, frame_id, timestamp):
        """Process individual track for faces, zones, events"""
        track_id = track.track_id

        # Initialize or update track state
        if track_id not in self.track_states:
            self._handle_track_entry(track, frame, frame_id, timestamp)
        else:
            self._update_track_state(track, frame, frame_id, timestamp)

        # Face recognition (for persons only)
        if track.class_name == 'person':
            face_result = self.face_recognizer.identify(frame, track.bbox)
            if face_result:
                self._handle_face_event(track_id, face_result, timestamp, frame_id)

        # Zone checking
        for zone in self.zones:
            violation = zone.check(track)
            if violation:
                self._handle_zone_event(track_id, zone, violation, timestamp, frame_id)
```

### 3.2 Track State Manager

```python
# netra/ai/track_state.py

from dataclasses import dataclass, field
from collections import deque
from typing import Optional, List, Dict
import time

@dataclass
class TrackState:
    """
    Maintains state for a single tracked object.
    Key to efficient storage - we only store events, not every frame.
    """
    track_id: str
    class_name: str
    camera_id: str

    # Timing
    first_seen: float
    last_seen: float
    first_frame: int
    last_frame: int

    # Event flags
    entry_event_generated: bool = False
    exit_event_generated: bool = False
    last_snapshot_time: float = 0.0
    snapshot_count: int = 0

    # Face info
    face_id: Optional[str] = None
    face_name: Optional[str] = None
    face_confidence: float = 0.0

    # Zone tracking
    current_zones: Dict[str, float] = field(default_factory=dict)  # zone_id -> entry_time
    zone_violations: List[dict] = field(default_factory=list)

    # Motion analysis
    positions: deque = field(default_factory=lambda: deque(maxlen=30))
    stationary_frames: int = 0
    total_distance: float = 0.0

    # Anomaly detection
    posture_history: deque = field(default_factory=lambda: deque(maxlen=10))
    anomaly_detected: bool = False

    def update(self, bbox: dict, timestamp: float, frame_id: int):
        """Update track with new detection"""
        self.last_seen = timestamp
        self.last_frame = frame_id

        # Track position
        center = ((bbox['x1'] + bbox['x2']) / 2, (bbox['y1'] + bbox['y2']) / 2)

        if self.positions:
            last_center = self.positions[-1]
            distance = ((center[0] - last_center[0])**2 +
                       (center[1] - last_center[1])**2) ** 0.5
            self.total_distance += distance

            # Check if stationary
            if distance < 5:  # pixels
                self.stationary_frames += 1
            else:
                self.stationary_frames = 0

        self.positions.append(center)

    def should_generate_snapshot(self, interval: float = 10.0) -> bool:
        """Check if periodic snapshot should be generated"""
        return (self.last_seen - self.last_snapshot_time) >= interval

    def is_loitering(self, threshold_seconds: float) -> bool:
        """Check if track has been stationary too long"""
        return self.stationary_frames >= (threshold_seconds * 30)  # Assuming 30 FPS

    def get_duration(self) -> float:
        """Get total track duration in seconds"""
        return self.last_seen - self.first_seen
```

### 3.3 Severity Levels (From App-V10)

```python
# netra/core/severity.py

"""
Numerical severity levels for events (1-10 scale)
Based on App-V10's security-focused approach
"""

class Severity:
    # Informational (1-3)
    DETECTION = 2          # Initial detection of new track
    STATE_CHANGE = 3       # Identity or posture change
    ZONE_EXIT = 3          # Normal zone exit

    # Warning (4-6)
    ZONE_ENTRY = 4         # Entered any zone
    LOITERING_ALERT = 5    # Exceeded loitering threshold
    UNKNOWN_FACE = 5       # Unknown person detected

    # Critical (7-10)
    RESTRICTED_BREACH = 9  # Entered restricted zone
    ANOMALY_CRITICAL = 8   # Fall detected, etc.

    @classmethod
    def get_label(cls, severity: int) -> str:
        if severity <= 3:
            return "info"
        elif severity <= 6:
            return "warning"
        else:
            return "critical"

    @classmethod
    def get_color(cls, severity: int) -> str:
        if severity <= 3:
            return "#00ff00"  # Green
        elif severity <= 6:
            return "#ff9900"  # Orange
        else:
            return "#ff3333"  # Red
```

---

## 4. AI/ML Pipeline

### 4.1 Model Specifications

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA AI MODEL SPECIFICATIONS                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  MODEL 1: YOLOv8n (Object Detection)                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  File: yolov8n.pt                                                    │    │
│  │  Size: ~6 MB                                                         │    │
│  │  Input: 640x640 RGB                                                  │    │
│  │  Classes: 80 COCO classes                                            │    │
│  │  Architecture: NMS-free end-to-end                                   │    │
│  │                                                                      │    │
│  │  Performance (RTX 3060):                                             │    │
│  │  - Inference: ~3ms/frame                                             │    │
│  │  - Throughput: ~60 FPS                                               │    │
│  │                                                                      │    │
│  │  Performance (CPU i7):                                               │    │
│  │  - Inference: ~65ms/frame                                            │    │
│  │  - Throughput: ~15 FPS                                               │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  MODEL 2: ByteTrack (Object Tracking)                                       │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Library: supervision (sv.ByteTrack)                                 │    │
│  │  Size: Built-in (no separate model file)                            │    │
│  │  Algorithm: IoU-based association + Kalman filter                   │    │
│  │                                                                      │    │
│  │  Configuration:                                                      │    │
│  │  - track_activation_threshold: 0.25                                 │    │
│  │  - lost_track_buffer: 30 frames                                     │    │
│  │  - minimum_matching_threshold: 0.8                                  │    │
│  │  - frame_rate: 30                                                   │    │
│  │                                                                      │    │
│  │  Why ByteTrack:                                                       │    │
│  │  - Built into ultralytics/supervision (no extra dependencies)       │    │
│  │  - Proven in App-V10 (already working code)                         │    │
│  │  - Fast and lightweight                                              │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  MODEL 3: InsightFace buffalo_l (Face Recognition)                          │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  File: insightface/models/buffalo_l/                                 │    │
│  │  Size: ~100 MB                                                       │    │
│  │  Embedding: 512-dimensional                                          │    │
│  │                                                                      │    │
│  │  Components:                                                         │    │
│  │  - det_10g.onnx: Face detection                                      │    │
│  │  - w600k_r50.onnx: Face recognition                                  │    │
│  │  - genderage.onnx: Age/Gender (optional)                             │    │
│  │                                                                      │    │
│  │  Configuration:                                                      │    │
│  │  - det_size: (640, 640)                                              │    │
│  │  - similarity_threshold: 0.50                                        │    │
│  │  - face_quality_threshold: 0.60                                      │    │
│  │                                                                      │    │
│  │  Index: FAISS IndexFlatIP (Inner Product / Cosine Similarity)       │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  MODEL 4: MediaPipe Pose (Posture Detection)                                │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Library: mediapipe                                                  │    │
│  │  Size: Auto-download (~10 MB)                                        │    │
│  │  Landmarks: 33 body keypoints                                        │    │
│  │                                                                      │    │
│  │  Detectable Postures:                                                │    │
│  │  - Standing (normal)                                                 │    │
│  │  - Sitting (normal)                                                  │    │
│  │  - Walking (normal)                                                  │    │
│  │  - Fallen (anomaly - triggers alert)                                 │    │
│  │  - Crouching (suspicious - context-dependent)                        │    │
│  │                                                                      │    │
│  │  Algorithm:                                                          │    │
│  │  - Analyze hip, knee, ankle positions                                │    │
│  │  - Track posture changes over time                                   │    │
│  │  - Detect sudden position changes (fall detection)                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  TOTAL MODEL SIZE: ~141 MB (excluding LLM)                                  │
│                                                                              │
│  LLM MODEL: Llama 3.2 (3B) via Ollama                                       │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Size: ~2 GB                                                         │    │
│  │  Context: 8K tokens                                                  │    │
│  │  Use: Natural language queries, report generation                    │    │
│  │  Runs: Separate Ollama server (not in camera subprocess)             │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Face Recognition Module (From App-V10)

```python
# netra/ai/face_recognition.py

import numpy as np
import faiss
import pickle
from pathlib import Path
from insightface.app import FaceAnalysis
from typing import Optional, Dict, List, Tuple

class NetraFaceRecognizer:
    """
    Face recognition using InsightFace + FAISS.
    Adapted from App-V10's proven implementation.
    """

    EMBEDDING_DIM = 512
    SIMILARITY_THRESHOLD = 0.50
    QUALITY_THRESHOLD = 0.60

    def __init__(self,
                 model_name: str = 'buffalo_l',
                 index_path: str = 'data/faces/netra_face_index.faiss',
                 meta_path: str = 'data/faces/netra_face_meta.pkl'):

        self.index_path = Path(index_path)
        self.meta_path = Path(meta_path)

        # Initialize InsightFace
        self.face_app = FaceAnalysis(
            name=model_name,
            providers=['CUDAExecutionProvider', 'CPUExecutionProvider']
        )
        self.face_app.prepare(ctx_id=0, det_size=(640, 640))

        # Initialize or load FAISS index
        self._init_index()

    def _init_index(self):
        """Initialize FAISS index and metadata"""
        if self.index_path.exists() and self.meta_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            with open(self.meta_path, 'rb') as f:
                self.face_meta = pickle.load(f)
        else:
            self.index = faiss.IndexFlatIP(self.EMBEDDING_DIM)
            self.face_meta = {}  # idx -> {"face_id": str, "name": str, "registered_at": str}
            self._save_index()

    def _save_index(self):
        """Persist index and metadata"""
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, 'wb') as f:
            pickle.dump(self.face_meta, f)

    def register_face(self, image: np.ndarray, face_id: str, name: str) -> bool:
        """
        Register a new face in the system.

        Args:
            image: Face image (cropped or full frame)
            face_id: Unique identifier for this face
            name: Human-readable name

        Returns:
            True if registration successful
        """
        faces = self.face_app.get(image)

        if not faces:
            return False

        face = faces[0]
        if face.det_score < self.QUALITY_THRESHOLD:
            return False

        # Normalize embedding for cosine similarity
        embedding = face.embedding / np.linalg.norm(face.embedding)

        # Add to FAISS index
        idx = self.index.ntotal
        self.index.add(np.array([embedding], dtype='float32'))

        # Store metadata
        self.face_meta[idx] = {
            "face_id": face_id,
            "name": name,
            "registered_at": datetime.now().isoformat()
        }

        self._save_index()
        return True

    def identify(self,
                 frame: np.ndarray,
                 person_bbox: Optional[Dict] = None) -> Optional[Dict]:
        """
        Identify face in frame or within bounding box.

        Args:
            frame: Full frame image
            person_bbox: Optional bounding box to crop

        Returns:
            Dict with face_id, name, similarity, is_known
            or None if no face detected
        """
        if person_bbox:
            # Crop to person region (with some padding for face)
            x1 = max(0, person_bbox['x1'] - 20)
            y1 = max(0, person_bbox['y1'] - 20)
            x2 = min(frame.shape[1], person_bbox['x2'] + 20)
            y2 = min(frame.shape[0], person_bbox['y2'] + 20)
            crop = frame[y1:y2, x1:x2]
        else:
            crop = frame

        faces = self.face_app.get(crop)

        if not faces:
            return None

        face = faces[0]
        if face.det_score < self.QUALITY_THRESHOLD:
            return {"face_detected": True, "quality_too_low": True}

        # Normalize and search
        embedding = face.embedding / np.linalg.norm(face.embedding)

        if self.index.ntotal == 0:
            return {
                "face_detected": True,
                "face_id": None,
                "name": None,
                "is_known": False,
                "bbox": self._get_face_bbox(face, person_bbox)
            }

        D, I = self.index.search(np.array([embedding], dtype='float32'), k=1)
        similarity = float(D[0][0])
        idx = int(I[0][0])

        if similarity >= self.SIMILARITY_THRESHOLD:
            meta = self.face_meta.get(idx, {})
            return {
                "face_detected": True,
                "face_id": meta.get("face_id"),
                "name": meta.get("name"),
                "similarity": similarity,
                "is_known": True,
                "bbox": self._get_face_bbox(face, person_bbox)
            }
        else:
            return {
                "face_detected": True,
                "face_id": None,
                "name": None,
                "similarity": similarity,
                "is_known": False,
                "bbox": self._get_face_bbox(face, person_bbox)
            }

    def _get_face_bbox(self, face, offset_bbox: Optional[Dict]) -> Dict:
        """Get face bounding box in original frame coordinates"""
        bbox = face.bbox.astype(int)
        if offset_bbox:
            return {
                "x1": int(bbox[0] + offset_bbox['x1'] - 20),
                "y1": int(bbox[1] + offset_bbox['y1'] - 20),
                "x2": int(bbox[2] + offset_bbox['x1'] - 20),
                "y2": int(bbox[3] + offset_bbox['y1'] - 20)
            }
        return {"x1": int(bbox[0]), "y1": int(bbox[1]),
                "x2": int(bbox[2]), "y2": int(bbox[3])}
```

---

## 5. Surveillance Features (From App-V10)

### 5.1 Zone Management System

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA ZONE MANAGEMENT SYSTEM                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ZONE TYPES                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                                                                        │  │
│  │  1. RESTRICTED ZONE (🔴 Red)                                          │  │
│  │     ┌─────────────────────────────────────────────────────────────┐   │  │
│  │     │  Trigger: Immediate alert on ANY entry                      │   │  │
│  │     │  Severity: 9 (Critical)                                     │   │  │
│  │     │  Use Cases:                                                 │   │  │
│  │     │    - Server rooms                                           │   │  │
│  │     │    - Cash vaults                                            │   │  │
│  │     │    - Emergency exits (during hours)                         │   │  │
│  │     │    - Construction areas                                     │   │  │
│  │     └─────────────────────────────────────────────────────────────┘   │  │
│  │                                                                        │  │
│  │  2. LOITERING ZONE (🟠 Orange)                                        │  │
│  │     ┌─────────────────────────────────────────────────────────────┐   │  │
│  │     │  Trigger: Alert after threshold time exceeded               │   │  │
│  │     │  Severity: 5 (Warning)                                      │   │  │
│  │     │  Config: time_threshold (default: 30 seconds)               │   │  │
│  │     │  Use Cases:                                                 │   │  │
│  │     │    - Building entrances                                     │   │  │
│  │     │    - ATM areas                                              │   │  │
│  │     │    - Parking lots                                           │   │  │
│  │     │    - Hallways                                               │   │  │
│  │     └─────────────────────────────────────────────────────────────┘   │  │
│  │                                                                        │  │
│  │  3. COUNTING ZONE (🟢 Green)                                          │  │
│  │     ┌─────────────────────────────────────────────────────────────┐   │  │
│  │     │  Trigger: Entry/Exit events for analytics                   │   │  │
│  │     │  Severity: 2 (Info)                                         │   │  │
│  │     │  Metrics: entry_count, exit_count, current_occupancy        │   │  │
│  │     │  Use Cases:                                                 │   │  │
│  │     │    - Room occupancy tracking                                │   │  │
│  │     │    - Foot traffic analysis                                  │   │  │
│  │     │    - Capacity management                                    │   │  │
│  │     └─────────────────────────────────────────────────────────────┘   │  │
│  │                                                                        │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ZONE SCHEMA                                                                │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  {                                                                     │  │
│  │    "zone_id": "zone_server_room_01",                                  │  │
│  │    "name": "Server Room Entrance",                                    │  │
│  │    "camera_id": "cam_hallway_01",                                     │  │
│  │    "type": "restricted",                                              │  │
│  │    "polygon": [                                                       │  │
│  │      {"x": 0.2, "y": 0.3},   // Normalized coordinates (0-1)         │  │
│  │      {"x": 0.6, "y": 0.3},                                            │  │
│  │      {"x": 0.6, "y": 0.8},                                            │  │
│  │      {"x": 0.2, "y": 0.8}                                             │  │
│  │    ],                                                                 │  │
│  │    "rules": {                                                         │  │
│  │      "time_threshold": null,     // For loitering zones              │  │
│  │      "allowed_face_ids": [],     // Whitelist (empty = none allowed) │  │
│  │      "active_schedule": {                                             │  │
│  │        "enabled": true,                                               │  │
│  │        "start": "18:00",                                              │  │
│  │        "end": "08:00"                                                 │  │
│  │      }                                                                │  │
│  │    },                                                                 │  │
│  │    "created_at": "2026-01-19T10:30:00Z",                             │  │
│  │    "updated_at": "2026-01-19T10:30:00Z"                              │  │
│  │  }                                                                     │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Zone Checker Implementation

```python
# netra/ai/zone_checker.py

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import time

@dataclass
class ZoneViolation:
    zone_id: str
    zone_name: str
    zone_type: str
    violation_type: str  # "entry", "loitering", "exit"
    severity: int
    time_in_zone: float
    track_id: str
    timestamp: float

class NetraZoneChecker:
    """
    Zone violation detector for surveillance.
    Handles restricted, loitering, and counting zones.
    """

    def __init__(self, zones: List[Dict]):
        self.zones = {z['zone_id']: Zone(z) for z in zones}
        self.track_zone_times = {}  # (track_id, zone_id) -> entry_time

    def check_track(self,
                    track_id: str,
                    bbox: Dict,
                    frame_width: int,
                    frame_height: int,
                    timestamp: float) -> List[ZoneViolation]:
        """
        Check if track violates any zones.

        Args:
            track_id: Track identifier
            bbox: Bounding box {"x1", "y1", "x2", "y2"}
            frame_width, frame_height: For coordinate normalization
            timestamp: Current timestamp

        Returns:
            List of ZoneViolation objects
        """
        violations = []

        # Get track center in normalized coordinates
        center_x = ((bbox['x1'] + bbox['x2']) / 2) / frame_width
        center_y = ((bbox['y1'] + bbox['y2']) / 2) / frame_height

        for zone_id, zone in self.zones.items():
            key = (track_id, zone_id)
            is_inside = zone.contains_point(center_x, center_y)
            was_inside = key in self.track_zone_times

            if is_inside and not was_inside:
                # Just entered zone
                self.track_zone_times[key] = timestamp

                if zone.type == "restricted":
                    violations.append(ZoneViolation(
                        zone_id=zone_id,
                        zone_name=zone.name,
                        zone_type="restricted",
                        violation_type="restricted_entry",
                        severity=9,
                        time_in_zone=0,
                        track_id=track_id,
                        timestamp=timestamp
                    ))
                elif zone.type == "counting":
                    violations.append(ZoneViolation(
                        zone_id=zone_id,
                        zone_name=zone.name,
                        zone_type="counting",
                        violation_type="zone_entry",
                        severity=2,
                        time_in_zone=0,
                        track_id=track_id,
                        timestamp=timestamp
                    ))

            elif is_inside and was_inside:
                # Still inside zone
                entry_time = self.track_zone_times[key]
                time_in_zone = timestamp - entry_time

                if zone.type == "loitering":
                    threshold = zone.config.get("time_threshold", 30)
                    if time_in_zone >= threshold:
                        # Check if we already alerted for this
                        if not zone.alerted_tracks.get(track_id):
                            zone.alerted_tracks[track_id] = True
                            violations.append(ZoneViolation(
                                zone_id=zone_id,
                                zone_name=zone.name,
                                zone_type="loitering",
                                violation_type="loitering_exceeded",
                                severity=5,
                                time_in_zone=time_in_zone,
                                track_id=track_id,
                                timestamp=timestamp
                            ))

            elif not is_inside and was_inside:
                # Just exited zone
                entry_time = self.track_zone_times.pop(key)
                time_in_zone = timestamp - entry_time

                if zone.type == "counting":
                    violations.append(ZoneViolation(
                        zone_id=zone_id,
                        zone_name=zone.name,
                        zone_type="counting",
                        violation_type="zone_exit",
                        severity=2,
                        time_in_zone=time_in_zone,
                        track_id=track_id,
                        timestamp=timestamp
                    ))

                # Clear loitering alert flag
                zone.alerted_tracks.pop(track_id, None)

        return violations


class Zone:
    """Single zone with polygon and configuration"""

    def __init__(self, config: Dict):
        self.zone_id = config['zone_id']
        self.name = config['name']
        self.type = config['type']
        self.polygon = config['polygon']  # List of {x, y} normalized
        self.config = config.get('rules', {})
        self.alerted_tracks = {}  # track_id -> bool (for loitering dedup)

    def contains_point(self, x: float, y: float) -> bool:
        """
        Ray casting algorithm for point-in-polygon.
        Works with normalized coordinates (0-1).
        """
        n = len(self.polygon)
        inside = False

        j = n - 1
        for i in range(n):
            xi, yi = self.polygon[i]['x'], self.polygon[i]['y']
            xj, yj = self.polygon[j]['x'], self.polygon[j]['y']

            if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
                inside = not inside
            j = i

        return inside
```

---

## 6. Data Layer Architecture

### 6.1 Event Schema (Complete)

```python
# netra/models/event.py

from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime
from enum import Enum

class EventType(str, Enum):
    TRACK_ENTRY = "track_entry"
    TRACK_EXIT = "track_exit"
    TRACK_SNAPSHOT = "track_snapshot"
    ZONE_VIOLATION = "zone_violation"
    LOITERING = "loitering"
    FACE_RECOGNIZED = "face_recognized"
    FACE_UNKNOWN = "face_unknown"
    ANOMALY = "anomaly"

class NetraEvent(BaseModel):
    """
    Universal event schema for Netra.AI
    All surveillance events follow this structure.
    """

    # Core identifiers
    event_id: str = Field(..., description="Unique event ID")
    event_type: EventType
    timestamp: datetime
    camera_id: str
    camera_name: str

    # Track information
    track_id: str
    class_name: str
    confidence: float
    bbox: Dict[str, int]  # x1, y1, x2, y2

    # Optional: Face information
    face: Optional[Dict] = Field(None, description="""
        {
            "face_id": "face_john_01",
            "name": "John Doe",
            "similarity": 0.87,
            "is_known": true
        }
    """)

    # Optional: Zone information
    zone: Optional[Dict] = Field(None, description="""
        {
            "zone_id": "zone_server_01",
            "zone_name": "Server Room",
            "zone_type": "restricted",
            "time_in_zone": 5.2
        }
    """)

    # Optional: Track summary (for exit events)
    track_summary: Optional[Dict] = Field(None, description="""
        {
            "duration_seconds": 45.2,
            "first_frame": 100,
            "last_frame": 1456,
            "snapshots_count": 4,
            "zones_visited": ["zone_01", "zone_02"]
        }
    """)

    # Optional: Anomaly details
    anomaly: Optional[Dict] = Field(None, description="""
        {
            "anomaly_type": "stationary_extended",
            "description": "Person stationary for >5 minutes",
            "severity": "medium"
        }
    """)

    # Severity (1-10 scale from App-V10)
    severity: int = Field(2, ge=1, le=10)
    severity_label: str = Field("info")  # info, warning, critical

    # Natural language description (for LLM/RAG)
    natural_description: str

    # Metadata
    frame_id: int
    processing_time_ms: Optional[float] = None

    class Config:
        json_schema_extra = {
            "example": {
                "event_id": "evt_cam01_42_entry_1705678900000",
                "event_type": "track_entry",
                "timestamp": "2026-01-19T14:30:00.000Z",
                "camera_id": "cam_lobby_01",
                "camera_name": "Lobby Camera",
                "track_id": "42",
                "class_name": "person",
                "confidence": 0.92,
                "bbox": {"x1": 100, "y1": 50, "x2": 200, "y2": 400},
                "face": {
                    "face_id": "face_john_01",
                    "name": "John Doe",
                    "similarity": 0.87,
                    "is_known": True
                },
                "severity": 4,
                "severity_label": "warning",
                "natural_description": "John Doe entered the lobby at 14:30",
                "frame_id": 4500
            }
        }
```

### 6.2 OpenSearch Index Configuration

```python
# netra/services/opensearch_service.py

NETRA_EVENTS_INDEX = {
    "settings": {
        "number_of_shards": 1,
        "number_of_replicas": 0,
        "analysis": {
            "analyzer": {
                "netra_analyzer": {
                    "type": "custom",
                    "tokenizer": "standard",
                    "filter": ["lowercase", "asciifolding"]
                }
            }
        }
    },
    "mappings": {
        "properties": {
            "event_id": {"type": "keyword"},
            "event_type": {"type": "keyword"},
            "timestamp": {"type": "date"},
            "camera_id": {"type": "keyword"},
            "camera_name": {"type": "text", "fields": {"keyword": {"type": "keyword"}}},

            "track_id": {"type": "keyword"},
            "class_name": {"type": "keyword"},
            "confidence": {"type": "float"},

            "bbox": {
                "properties": {
                    "x1": {"type": "integer"},
                    "y1": {"type": "integer"},
                    "x2": {"type": "integer"},
                    "y2": {"type": "integer"}
                }
            },

            "face": {
                "properties": {
                    "face_id": {"type": "keyword"},
                    "name": {"type": "text", "fields": {"keyword": {"type": "keyword"}}},
                    "similarity": {"type": "float"},
                    "is_known": {"type": "boolean"}
                }
            },

            "zone": {
                "properties": {
                    "zone_id": {"type": "keyword"},
                    "zone_name": {"type": "text"},
                    "zone_type": {"type": "keyword"},
                    "time_in_zone": {"type": "float"}
                }
            },

            "severity": {"type": "integer"},
            "severity_label": {"type": "keyword"},

            "natural_description": {
                "type": "text",
                "analyzer": "netra_analyzer"
            },

            "frame_id": {"type": "integer"}
        }
    }
}
```

---

## 7. LLM & RAG Integration

### 7.1 Netra Chat Service

```python
# netra/services/llm_service.py

from langchain_community.llms import Ollama
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

class NetraChatService:
    """
    Natural language interface for Netra.AI surveillance system.
    Combines LLM with RAG for intelligent querying.
    """

    SYSTEM_PROMPT = """You are Netra AI (नेत्र.AI), an intelligent surveillance assistant.
You help security personnel query and understand surveillance data.

You have access to:
- Camera feeds and their status
- Detection events (people, objects entering/exiting)
- Face recognition logs
- Zone violation alerts
- Anomaly detection reports

When answering questions:
1. Be concise and security-focused
2. Include timestamps and camera names
3. Highlight any security concerns
4. If you don't have data, say so clearly

Current context from surveillance system:
{context}

Question: {question}
Answer:"""

    def __init__(self):
        self.llm = Ollama(
            model="llama3.2:3b",
            base_url="http://localhost:11434"
        )
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text")

        self.vectorstore = Chroma(
            collection_name="netra_events",
            embedding_function=self.embeddings,
            persist_directory="./data/chromadb"
        )

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 10}),
            chain_type_kwargs={
                "prompt": PromptTemplate(
                    template=self.SYSTEM_PROMPT,
                    input_variables=["context", "question"]
                )
            }
        )

    def query(self, question: str) -> str:
        """
        Query the surveillance system in natural language.

        Examples:
        - "Who entered the building in the last hour?"
        - "Were there any zone violations today?"
        - "Show me all John Doe sightings"
        - "Any suspicious activity in the parking lot?"
        """
        return self.qa_chain.run(question)

    def add_event_to_knowledge(self, event: dict):
        """Add new event to vector store for RAG"""
        text = event['natural_description']
        metadata = {
            "event_id": event['event_id'],
            "event_type": event['event_type'],
            "camera_id": event['camera_id'],
            "timestamp": event['timestamp'].isoformat(),
            "severity": event['severity']
        }
        self.vectorstore.add_texts([text], metadatas=[metadata])
```

### 7.2 MCP Tools for LLM

```python
# netra/mcp/tools.py

"""
Model Context Protocol (MCP) tools for Netra.AI
These tools give the LLM ability to query the surveillance system.
"""

NETRA_MCP_TOOLS = [
    {
        "name": "netra_search_events",
        "description": "Search surveillance events by criteria",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Natural language search query"
                },
                "camera_id": {
                    "type": "string",
                    "description": "Filter by camera ID"
                },
                "event_type": {
                    "type": "string",
                    "enum": ["track_entry", "track_exit", "zone_violation",
                            "face_recognized", "anomaly"]
                },
                "time_range": {
                    "type": "object",
                    "properties": {
                        "start": {"type": "string", "format": "date-time"},
                        "end": {"type": "string", "format": "date-time"}
                    }
                },
                "severity_min": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 10
                }
            }
        }
    },
    {
        "name": "netra_get_camera_status",
        "description": "Get current status of cameras",
        "parameters": {
            "type": "object",
            "properties": {
                "camera_id": {
                    "type": "string",
                    "description": "Specific camera ID or 'all'"
                }
            }
        }
    },
    {
        "name": "netra_person_timeline",
        "description": "Get timeline of a person's movements across cameras",
        "parameters": {
            "type": "object",
            "properties": {
                "face_id": {"type": "string"},
                "person_name": {"type": "string"},
                "date": {"type": "string", "format": "date"}
            }
        }
    },
    {
        "name": "netra_zone_analytics",
        "description": "Get analytics for zones",
        "parameters": {
            "type": "object",
            "properties": {
                "zone_id": {"type": "string"},
                "metric": {
                    "type": "string",
                    "enum": ["entry_count", "exit_count", "avg_duration",
                            "violations", "occupancy"]
                },
                "time_range": {
                    "type": "object",
                    "properties": {
                        "start": {"type": "string"},
                        "end": {"type": "string"}
                    }
                }
            }
        }
    },
    {
        "name": "netra_generate_report",
        "description": "Generate surveillance reports",
        "parameters": {
            "type": "object",
            "properties": {
                "report_type": {
                    "type": "string",
                    "enum": ["daily_summary", "incident_report", "zone_report",
                            "person_activity"]
                },
                "date": {"type": "string", "format": "date"},
                "camera_ids": {
                    "type": "array",
                    "items": {"type": "string"}
                }
            }
        }
    }
]
```

---

## 8. API Specifications

### 8.1 API Endpoints Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        NETRA.AI API ENDPOINTS                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  BASE URL: /api/netra/v1                                                    │
│                                                                              │
│  CAMERA MANAGEMENT                                                          │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  GET    /cameras              List all cameras                        │  │
│  │  POST   /cameras              Add new camera                          │  │
│  │  GET    /cameras/{id}         Get camera details                      │  │
│  │  PUT    /cameras/{id}         Update camera config                    │  │
│  │  DELETE /cameras/{id}         Remove camera                           │  │
│  │                                                                        │  │
│  │  POST   /cameras/{id}/start   Start processing                        │  │
│  │  POST   /cameras/{id}/stop    Stop processing                         │  │
│  │  GET    /cameras/{id}/status  Get camera status                       │  │
│  │  GET    /cameras/{id}/stream  Get video stream URL                    │  │
│  │  GET    /cameras/{id}/events  SSE event stream                        │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  EVENT MANAGEMENT                                                           │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  GET    /events               List events (paginated)                 │  │
│  │  GET    /events/{id}          Get event details                       │  │
│  │  GET    /events/search        Search events (query params)            │  │
│  │  GET    /events/stream        SSE for all events                      │  │
│  │  GET    /events/analytics     Event statistics                        │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ZONE MANAGEMENT                                                            │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  GET    /zones                List all zones                          │  │
│  │  POST   /zones                Create zone                             │  │
│  │  GET    /zones/{id}           Get zone details                        │  │
│  │  PUT    /zones/{id}           Update zone                             │  │
│  │  DELETE /zones/{id}           Delete zone                             │  │
│  │  GET    /zones/{id}/analytics Zone statistics                         │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  FACE MANAGEMENT                                                            │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  GET    /faces                List registered faces                   │  │
│  │  POST   /faces                Register new face                       │  │
│  │  GET    /faces/{id}           Get face details                        │  │
│  │  PUT    /faces/{id}           Update face info                        │  │
│  │  DELETE /faces/{id}           Remove face                             │  │
│  │  POST   /faces/search         Search by face image                    │  │
│  │  GET    /faces/{id}/timeline  Face sightings timeline                 │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  NETRA CHAT (LLM)                                                           │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  POST   /chat                 Send chat message                       │  │
│  │  GET    /chat/history         Get chat history                        │  │
│  │  POST   /chat/clear           Clear chat history                      │  │
│  │  POST   /reports/generate     Generate report via LLM                 │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  AUTHENTICATION                                                             │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  POST   /auth/login           Login                                   │  │
│  │  POST   /auth/logout          Logout                                  │  │
│  │  GET    /auth/me              Get current user                        │  │
│  │  POST   /auth/refresh         Refresh token                           │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  USER MANAGEMENT (Admin only)                                               │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │  GET    /users                List users                              │  │
│  │  POST   /users                Create user                             │  │
│  │  PUT    /users/{id}           Update user                             │  │
│  │  DELETE /users/{id}           Delete user                             │  │
│  │  PUT    /users/{id}/cameras   Assign cameras to user                  │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 9. Frontend Architecture

### 9.1 React Component Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      NETRA DASHBOARD (React + TypeScript)                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  src/                                                                       │
│  ├── components/                                                            │
│  │   ├── Dashboard/                                                         │
│  │   │   ├── CameraGrid.tsx         // Multi-camera view                   │
│  │   │   ├── CameraCard.tsx         // Single camera feed + overlay        │
│  │   │   ├── LiveOverlay.tsx        // Bounding boxes + labels             │
│  │   │   └── StatusBar.tsx          // Camera status indicators            │
│  │   │                                                                      │
│  │   ├── Events/                                                            │
│  │   │   ├── EventList.tsx          // Paginated event list                │
│  │   │   ├── EventCard.tsx          // Single event display                │
│  │   │   ├── EventTimeline.tsx      // Timeline visualization              │
│  │   │   ├── EventFilters.tsx       // Filter controls                     │
│  │   │   └── EventSearch.tsx        // Search input                        │
│  │   │                                                                      │
│  │   ├── Zones/                                                             │
│  │   │   ├── ZoneManager.tsx        // Zone CRUD interface                 │
│  │   │   ├── ZoneCanvas.tsx         // Draw zones on video                 │
│  │   │   ├── ZoneList.tsx           // List of zones                       │
│  │   │   └── ZoneEditor.tsx         // Edit zone properties                │
│  │   │                                                                      │
│  │   ├── Faces/                                                             │
│  │   │   ├── FaceManager.tsx        // Face registration                   │
│  │   │   ├── FaceCard.tsx           // Single face display                 │
│  │   │   ├── FaceRegistration.tsx   // Upload/capture face                 │
│  │   │   └── FaceTimeline.tsx       // Person movement history             │
│  │   │                                                                      │
│  │   ├── Chat/                                                              │
│  │   │   ├── ChatInterface.tsx      // Main chat component                 │
│  │   │   ├── MessageList.tsx        // Chat messages                       │
│  │   │   ├── InputBox.tsx           // Chat input                          │
│  │   │   └── SuggestionChips.tsx    // Quick query suggestions             │
│  │   │                                                                      │
│  │   ├── Alerts/                                                            │
│  │   │   ├── AlertPanel.tsx         // Real-time alert panel               │
│  │   │   ├── AlertCard.tsx          // Single alert                        │
│  │   │   └── AlertSound.tsx         // Audio alerts                        │
│  │   │                                                                      │
│  │   └── Common/                                                            │
│  │       ├── Navbar.tsx             // Top navigation                      │
│  │       ├── Sidebar.tsx            // Side navigation                     │
│  │       ├── LoadingSpinner.tsx                                            │
│  │       └── ErrorBoundary.tsx                                             │
│  │                                                                          │
│  ├── pages/                                                                 │
│  │   ├── Dashboard.tsx              // Main dashboard                      │
│  │   ├── Cameras.tsx                // Camera management                   │
│  │   ├── Events.tsx                 // Event history                       │
│  │   ├── Zones.tsx                  // Zone management                     │
│  │   ├── Faces.tsx                  // Face management                     │
│  │   ├── Chat.tsx                   // Netra Chat                          │
│  │   ├── Analytics.tsx              // Reports & analytics                 │
│  │   ├── Settings.tsx               // System settings                     │
│  │   └── Login.tsx                  // Authentication                      │
│  │                                                                          │
│  ├── hooks/                                                                 │
│  │   ├── useSSE.ts                  // Server-Sent Events hook             │
│  │   ├── useCamera.ts               // Camera operations                   │
│  │   ├── useEvents.ts               // Event queries                       │
│  │   └── useAuth.ts                 // Authentication                      │
│  │                                                                          │
│  ├── services/                                                              │
│  │   ├── api.ts                     // Axios instance                      │
│  │   ├── sse.ts                     // SSE connection manager              │
│  │   └── storage.ts                 // Local storage helpers               │
│  │                                                                          │
│  ├── store/                                                                 │
│  │   ├── index.ts                   // Zustand store setup                 │
│  │   ├── cameraSlice.ts             // Camera state                        │
│  │   ├── eventSlice.ts              // Event state                         │
│  │   ├── alertSlice.ts              // Alert state                         │
│  │   └── authSlice.ts               // Auth state                          │
│  │                                                                          │
│  └── types/                                                                 │
│      ├── camera.ts                  // Camera types                        │
│      ├── event.ts                   // Event types                         │
│      ├── zone.ts                    // Zone types                          │
│      └── face.ts                    // Face types                          │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 10. Project Structure

### 10.1 Microservice Architecture (Recommended)

```
netra-ai/
│
├── services/
│   │
│   ├── backend/                          # MAIN BACKEND (Port 8000)
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py                   # FastAPI entry point
│   │   │   ├── config.py                 # Configuration
│   │   │   │
│   │   │   ├── api/v1/
│   │   │   │   ├── cameras.py            # Camera CRUD & control
│   │   │   │   ├── events.py             # Event search & retrieval
│   │   │   │   ├── zones.py              # Zone management
│   │   │   │   ├── faces.py              # Face registration
│   │   │   │   ├── chat.py               # Chat (calls intelligence-service)
│   │   │   │   ├── reports.py            # Reports (calls intelligence-service)
│   │   │   │   ├── analytics.py          # Analytics endpoints
│   │   │   │   ├── streams.py            # Video streaming (SSE)
│   │   │   │   └── health.py             # Health check
│   │   │   │
│   │   │   ├── ai/
│   │   │   │   ├── detector.py           # YOLOv8 wrapper
│   │   │   │   ├── tracker.py            # ByteTrack wrapper
│   │   │   │   ├── face_recognition.py   # InsightFace + FAISS
│   │   │   │   ├── pose_detector.py      # MediaPipe wrapper
│   │   │   │   ├── zone_checker.py       # Zone violation detection
│   │   │   │   └── netra_processor.py    # Main AI pipeline
│   │   │   │
│   │   │   ├── services/
│   │   │   │   ├── camera_manager.py     # Multi-process camera management
│   │   │   │   ├── event_processor.py    # Event generation
│   │   │   │   ├── track_state.py        # Track lifecycle management
│   │   │   │   ├── opensearch_client.py  # OpenSearch client
│   │   │   │   ├── minio_client.py       # MinIO client
│   │   │   │   ├── event_aggregator.py   # Collect events from all cameras
│   │   │   │   └── intelligence_client.py # Call intelligence-service
│   │   │   │
│   │   │   ├── models/                   # Pydantic schemas
│   │   │   │   ├── camera.py
│   │   │   │   ├── event.py
│   │   │   │   ├── zone.py
│   │   │   │   ├── face.py
│   │   │   │   └── track.py
│   │   │   │
│   │   │   └── core/
│   │   │       ├── database.py           # SQLite + connections
│   │   │       └── security.py           # Auth/RBAC
│   │   │
│   │   ├── ai_models/                    # AI model files
│   │   │   ├── yolov8n.pt
│   │   │   └── buffalo_l/                # InsightFace
│   │   │
│   │   ├── data/
│   │   │   ├── netra.db                  # SQLite config
│   │   │   ├── faces/                    # Face images
│   │   │   └── logs/                     # JSONL backup
│   │   │
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── .env.example
│   │
│   │
│   └── intelligence-service/             # LLM/RAG SERVICE (Port 8001)
│       ├── app/
│       │   ├── __init__.py
│       │   ├── main.py                   # FastAPI entry point
│       │   ├── config.py
│       │   │
│       │   ├── api/
│       │   │   ├── chat.py               # Chat endpoints
│       │   │   ├── reports.py            # Report generation
│       │   │   ├── rag.py                # RAG query endpoints
│       │   │   └── health.py
│       │   │
│       │   ├── llm/
│       │   │   ├── ollama_client.py      # Ollama API client
│       │   │   ├── groq_client.py        # Groq API client (demo)
│       │   │   ├── prompt_templates.py   # System prompts
│       │   │   └── response_generator.py # Generate responses
│       │   │
│       │   ├── rag/
│       │   │   ├── pipeline.py           # RAG orchestration
│       │   │   ├── query_processor.py    # NL → structured query
│       │   │   ├── context_builder.py    # Build context from events
│       │   │   ├── embedding_service.py  # Text → vectors
│       │   │   └── chromadb_client.py    # Vector store client
│       │   │
│       │   ├── mcp/
│       │   │   ├── server.py             # MCP server
│       │   │   └── tools.py              # MCP tool definitions
│       │   │
│       │   ├── reports/
│       │   │   ├── generator.py          # Report generation
│       │   │   ├── pdf_export.py         # PDF export
│       │   │   └── templates/
│       │   │       ├── daily_summary.py
│       │   │       ├── incident_report.py
│       │   │       └── zone_report.py
│       │   │
│       │   ├── analytics/
│       │   │   ├── event_stats.py        # Event statistics
│       │   │   ├── zone_analytics.py     # Zone metrics
│       │   │   └── person_timeline.py    # Track person across cameras
│       │   │
│       │   └── models/
│       │       ├── chat.py
│       │       ├── report.py
│       │       └── query.py
│       │
│       ├── data/
│       │   └── chromadb/                 # Vector database
│       │
│       ├── requirements.txt
│       ├── Dockerfile
│       └── .env.example
│
│
├── frontend/                             # REACT UI (Port 3000)
│   ├── src/
│   │   ├── pages/                        # Page-wise structure
│   │   │   ├── Dashboard/
│   │   │   ├── Cameras/
│   │   │   ├── Events/
│   │   │   ├── Zones/
│   │   │   ├── Faces/
│   │   │   ├── Chat/
│   │   │   ├── Analytics/
│   │   │   └── Settings/
│   │   │
│   │   ├── components/common/            # Shared components
│   │   ├── services/                     # API clients
│   │   ├── hooks/                        # Custom React hooks
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
│
├── poc/                                  # Proof of Concept scripts
│   ├── 01_phone_camera.py
│   ├── 02_yolo_detection.py
│   ├── 03_two_camera_test.py
│   ├── 04_opensearch_events.py
│   └── 05_groq_rag_test.py
│
├── docker/
│   ├── docker-compose.yml
│   ├── docker-compose.dev.yml
│   └── docker-compose.prod.yml
│
├── scripts/
│   ├── setup.sh
│   ├── start_dev.sh
│   ├── download_models.sh
│   └── seed_data.sh
│
├── tests/
│   ├── unit/
│   │   ├── backend/
│   │   └── intelligence/
│   └── integration/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── API.md
│   └── SETUP.md
│
├── .env.example
├── .gitignore
└── README.md
```

### 10.2 Team Assignment

| Service | Owner | Port | Responsibility |
|---------|-------|------|----------------|
| `services/backend/` | Team Member 1 | 8000 | Cameras, AI, Events, Zones, Faces |
| `services/intelligence-service/` | Team Member 2 | 8001 | LLM, RAG, Chat, Reports, MCP |
| `frontend/` | Team Member 3 | 3000 | React UI, Pages, Components |

---

## 11. Implementation Phases

### Phase 1: Core AI Pipeline (Week 1-2)
- [ ] Project structure setup
- [ ] YOLOv8n detector implementation
- [ ] ByteTrack tracker integration
- [ ] Track state management
- [ ] Basic event generation (entry/exit/snapshot)
- [ ] JSONL logging
- [ ] CLI testing tool

### Phase 2: Face & Zone Features (Week 3-4)
- [ ] InsightFace integration
- [ ] FAISS index management
- [ ] Face registration API
- [ ] Zone data model
- [ ] Zone checker implementation
- [ ] Loitering detection
- [ ] MediaPipe pose (basic)

### Phase 3: Backend API (Week 5-6)
- [ ] FastAPI application setup
- [ ] Camera management endpoints
- [ ] Multi-process camera manager
- [ ] SSE event streaming
- [ ] Event endpoints
- [ ] Zone endpoints
- [ ] Face endpoints
- [ ] SQLite configuration

### Phase 4: Data Storage (Week 7)
- [ ] OpenSearch setup & indices
- [ ] Event indexing service
- [ ] Search API
- [ ] MinIO setup
- [ ] Video clip storage
- [ ] ChromaDB setup

### Phase 5: Frontend Dashboard (Week 8-9)
- [ ] React + TypeScript setup
- [ ] Camera grid view
- [ ] Live video with overlays
- [ ] Event timeline
- [ ] Zone editor (drawing)
- [ ] Face manager
- [ ] Alert panel

### Phase 6: LLM Integration (Week 10)
- [ ] Ollama setup
- [ ] RAG pipeline
- [ ] Chat interface
- [ ] MCP tools
- [ ] Report generation

### Phase 7: Auth & Polish (Week 11-12)
- [ ] Authentication system
- [ ] RBAC implementation
- [ ] Error handling
- [ ] Performance optimization
- [ ] Testing
- [ ] Documentation

---

## 12. Configuration & Deployment

### 12.1 Environment Variables

```bash
# .env.example

# Netra.AI Configuration
NETRA_ENV=development
NETRA_DEBUG=true
NETRA_SECRET_KEY=your-secret-key-here

# Database
OPENSEARCH_URL=http://localhost:9200
OPENSEARCH_USER=admin
OPENSEARCH_PASSWORD=admin

# Storage
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# Redis
REDIS_URL=redis://localhost:6379

# LLM
OLLAMA_URL=http://localhost:11434
LLM_MODEL=llama3.2:3b
EMBEDDING_MODEL=nomic-embed-text

# AI Models
YOLO_MODEL_PATH=models/yolov8n.pt
FACE_MODEL_NAME=buffalo_l
# ByteTrack is in supervision library (no model path needed)

# Face Recognition
FACE_SIMILARITY_THRESHOLD=0.50
FACE_QUALITY_THRESHOLD=0.60

# Processing
DEFAULT_FPS=30
PROCESS_EVERY_N_FRAMES=1
SNAPSHOT_INTERVAL_SECONDS=10
```

### 12.2 Docker Compose

```yaml
# docker/docker-compose.yml

version: '3.8'

services:
  netra-api:
    build:
      context: ../backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - NETRA_ENV=production
    volumes:
      - ../backend/data:/app/data
      - ../backend/models:/app/models
    depends_on:
      - opensearch
      - minio
      - redis

  netra-frontend:
    build:
      context: ../frontend
      dockerfile: Dockerfile
    ports:
      - "3000:80"
    depends_on:
      - netra-api

  opensearch:
    image: opensearchproject/opensearch:2.11.0
    ports:
      - "9200:9200"
    environment:
      - discovery.type=single-node
      - OPENSEARCH_INITIAL_ADMIN_PASSWORD=Admin@123
    volumes:
      - opensearch-data:/usr/share/opensearch/data

  minio:
    image: minio/minio:latest
    ports:
      - "9000:9000"
      - "9001:9001"
    command: server /data --console-address ":9001"
    environment:
      - MINIO_ROOT_USER=minioadmin
      - MINIO_ROOT_PASSWORD=minioadmin
    volumes:
      - minio-data:/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis-data:/data

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama-data:/root/.ollama

volumes:
  opensearch-data:
  minio-data:
  redis-data:
  ollama-data:
```

---

## Quick Start Commands

```bash
# 1. Clone and setup
git clone <repo-url> netra-ai
cd netra-ai

# 2. Download AI models
python scripts/download_models.py

# 3. Start infrastructure
docker-compose -f docker/docker-compose.yml up -d opensearch minio redis ollama

# 4. Install backend dependencies
cd backend
pip install -r requirements.txt

# 5. Start backend
uvicorn netra.main:app --reload --port 8000

# 6. Install frontend dependencies
cd ../frontend
npm install

# 7. Start frontend
npm run dev

# 8. Pull LLM model
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

---

**Document Status:** Complete Specification Ready
**Next Step:** Begin Phase 1 - Core AI Pipeline Implementation

---

*Netra.AI (नेत्र.AI) - Intelligent Eyes for Modern Security*