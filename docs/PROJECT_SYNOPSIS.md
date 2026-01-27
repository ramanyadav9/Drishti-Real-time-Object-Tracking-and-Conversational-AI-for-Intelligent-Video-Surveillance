# PROJECT SYNOPSIS

---

**Project Title:** Drishti: Real-time Object Tracking and Conversational AI for Intelligent Video Surveillance

**Academic Year:** 2025-2026

**Degree:** B.Tech Final Year Project

**Department:** Computer Science & Engineering

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Literature Survey](#2-literature-survey)
3. [Problem Statement](#3-problem-statement)
4. [Objectives of the Project](#4-objectives-of-the-project)
5. [Design and Block Diagram](#5-design-and-block-diagram)
6. [Expected Results and Discussion](#6-expected-results-and-discussion)
7. [Work Plan](#7-work-plan)
8. [References](#8-references)

---

## 1. Introduction

### 1.1 Project Overview

**Drishti** (दृष्टि - meaning "vision" or "sight" in Sanskrit) is an AI-powered intelligent surveillance system that combines real-time object detection and tracking with conversational AI capabilities. The system transforms traditional CCTV infrastructure into an interactive security assistant that users can query using natural language.

### 1.2 The Core Innovation

Instead of monitoring multiple dashboards or scrolling through hours of footage, users can simply ask questions like:
- *"Show me when someone entered the restricted area today"*
- *"Are there any people near the main gate right now?"*
- *"What triggered the alert at 2 AM?"*

The system provides instant, contextual answers through a ChatGPT-like conversational interface.

### 1.3 Key Capabilities

| Capability | Description |
|------------|-------------|
| **Live Monitoring** | Ask questions about what's happening NOW across all cameras |
| **Historical Search** | Natural language queries for recorded events |
| **Proactive Alerts** | AI notifies of unusual activities with context |
| **Multi-Turn Dialogue** | Follow-up questions like "Show me more details" or "What happened before that?" |
| **Face Recognition** | Identify known individuals and track their movements |
| **Zone Management** | Define restricted, loitering, and counting zones |

### 1.4 Technology Foundation

The system integrates multiple cutting-edge technologies:
- **YOLOv8 + ByteTrack** for real-time detection and tracking
- **InsightFace + FAISS** for face recognition
- **Local LLM (Groq/Ollama)** for conversational AI
- **RAG Pipeline (ChromaDB)** for semantic search
- **FastAPI + React** for backend and frontend
- **OpenSearch + MinIO** for event storage and media

### 1.5 Privacy-First Approach

Drishti processes all video data locally on-premises. No footage or detection data is sent to external cloud services, ensuring compliance with GDPR and DPDP Act 2023.

---

## 2. Literature Survey

### Survey 1: Intelligence Video Surveillance Using Deep Learning

| Field | Details |
|-------|---------|
| **Authors** | A.B. Pawar, S.R. Sakhare |
| **Year** | 2024 |
| **Venue** | International Journal of Advanced Research in Science, Vol. 11, No. 5 |

**Summary:** Introduces TAC-Net framework for anomaly detection using contrastive learning, achieving 92.3% accuracy. CNN-RNN hybrid architectures outperform traditional methods by 35%.

**Gap Identified:** Focuses entirely on automated detection and alerting. No natural language interface for operators. Outputs only to traditional dashboards with no conversational capability.

---

### Survey 2: YOLOv10: Real-Time End-to-End Object Detection

| Field | Details |
|-------|---------|
| **Authors** | A. Wang, et al. |
| **Year** | 2024 |
| **Venue** | NeurIPS 2024 (Conference on Neural Information Processing Systems) |

**Summary:** Eliminates NMS bottleneck, reducing post-processing latency by 46%. Achieves 30+ FPS on edge devices while maintaining 99.2% accuracy of YOLOv9.

**Gap Identified:** Only detects objects, cannot explain or answer questions about detections. No semantic understanding of "why" something was detected. No integration with language models.

---

### Survey 3: Deep Learning-Based Anomaly Detection in Video Surveillance

| Field | Details |
|-------|---------|
| **Authors** | H.T. Duong, et al. |
| **Year** | 2023 |
| **Venue** | IEEE Access |

**Summary:** Achieves 94.2% accuracy in detecting unusual behaviors. Deep learning models outperform rule-based systems for real-time anomaly detection.

**Gap Identified:** Alerts sent as notifications only (one-way communication). No interactive Q&A about anomalies. Cannot ask follow-up questions like "What happened before this?" Operators must manually review footage after alert.

---

### Survey 4: Natural Language Search in Video Surveillance

| Field | Details |
|-------|---------|
| **Authors** | CheckVideo Industry Report |
| **Year** | 2025 |
| **Venue** | CheckVideo Industry Report |

**Summary:** Natural language search for archived footage reduces search time from hours to minutes. Users can search with queries like "red car in parking lot".

**Gap Identified:** Only works on recorded/archived videos, not live feeds. No real-time conversational monitoring. Cannot ask questions about what's happening "right now". Limited to simple search, not multi-turn dialogue.

---

### Survey 5: Privacy-Preserving AI Video Surveillance with Edge Intelligence

| Field | Details |
|-------|---------|
| **Authors** | Fluendo Research |
| **Year** | 2025 |
| **Venue** | Fluendo Technical Blog |

**Summary:** Local AI processing protects privacy (GDPR compliant). Edge computing reduces bandwidth and cloud costs. Sensitive data never leaves premises.

**Gap Identified:** Still uses traditional dashboards for monitoring. No conversational interface for accessing local data. Requires technical knowledge to query processed data.

---

### Survey 6: VideoRAG: Chat with Your Videos

| Field | Details |
|-------|---------|
| **Authors** | HKU Data Science Lab |
| **Year** | 2025 |
| **Venue** | arXiv Preprint |

**Summary:** RAG framework for extremely long-context videos (2+ hours). Handles videos up to 4 hours long with 94% query accuracy.

**Gap Identified:** Focuses on pre-recorded, long-form videos (movies, lectures). Does not handle live data streams or real-time detection logs that update continuously.

---

### Research Gap Summary

| Feature | Existing Systems | Drishti |
|---------|-----------------|---------|
| Real-Time Detection | Yes | Yes |
| Anomaly Alerts | Yes | Yes |
| Privacy (Local AI) | Some Systems | Yes |
| Natural Language Search | Archives Only | Live + Archives |
| **Live Conversational Q&A** | **NO** | **YES** |
| **Multi-Turn Dialogue** | **NO** | **YES** |
| **Context-Aware Responses** | **NO** | **YES** |

---

## 3. Problem Statement

### 3.1 Core Problem

Traditional CCTV surveillance systems are passive recording devices that create massive amounts of video data but provide minimal intelligence, requiring hours of manual review to find specific incidents.

### 3.2 Specific Problems

1. **Information Overload:** Security operators monitor 10-20 camera feeds simultaneously while only being able to effectively watch 4-6 cameras at once, leading to 95% of footage never being reviewed.

2. **Complex Interfaces:** Video Management Systems require extensive technical training and 20-40 minutes per incident for manual footage search.

3. **One-Way Communication:** Systems only send alerts without context. Users cannot ask "Why was this flagged?" or request follow-up information.

4. **Storage Inefficiency:** Traditional systems store 1TB+ per camera per month with 99% of footage never analyzed.

5. **Delayed Response:** Threats are discovered only after incidents occur due to lack of real-time intelligent analysis.

6. **Privacy Concerns:** Cloud-based AI systems expose sensitive footage to third parties, creating GDPR/DPDP compliance challenges.

---

## 4. Objectives of the Project

### Objective 1: Real-Time Object Detection and Tracking

Implement YOLOv8 object detection with ByteTrack for persistent tracking across frames. The system will achieve 20-30 FPS processing, support 80 COCO object classes, and maintain >90% detection accuracy on standard benchmarks.

### Objective 2: Face Recognition System

Deploy InsightFace buffalo_l model for face detection and embedding extraction. Build FAISS index for fast 512-dimensional similarity search with configurable threshold (default 0.50). Support face registration workflow and real-time identification.

### Objective 3: Zone-Based Security Alerts

Enable polygon-based zone definition on camera feeds through an interactive editor. Implement three zone types:
- **Restricted Zones:** Immediate alerts on any entry
- **Loitering Zones:** Alerts after configurable time threshold
- **Counting Zones:** Track entry/exit for occupancy analytics

### Objective 4: Track-Based Efficient Storage

Store only meaningful events (track entry, exit, snapshots, violations) instead of raw video frames. Achieve 99.5% storage reduction compared to traditional systems. Index events in OpenSearch for fast retrieval.

### Objective 5: Natural Language Chat Interface

Integrate LLM (Groq API for demo, Ollama for production) with RAG pipeline using ChromaDB. Enable multi-turn conversational queries with context retention. Support queries about both live feeds and historical events.

### Objective 6: User-Friendly Dashboard

Build React frontend with:
- Live camera feed grid with detection overlays
- Zone editor with polygon drawing capability
- Event timeline and search interface
- Conversational chat panel
- Face management and analytics pages

---

## 5. Design and Block Diagram

### 5.1 System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DRISHTI SYSTEM ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                           PRESENTATION LAYER                                 │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                     DRISHTI DASHBOARD (React + JSX)                    │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌───────────┐  │  │
│  │  │  Live Feeds  │  │    Zone      │  │   Events &   │  │  Drishti  │  │  │
│  │  │  Camera Grid │  │   Editor     │  │   Timeline   │  │   Chat    │  │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └───────────┘  │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌───────────┐  │  │
│  │  │    Face      │  │   Alerts     │  │  Analytics   │  │  Settings │  │  │
│  │  │   Manager    │  │   Panel      │  │   Reports    │  │           │  │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └───────────┘  │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                              │ SSE + REST API                               │
│                              ▼                                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                           APPLICATION LAYER                                  │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                  MAIN BACKEND (FastAPI - Port 8000)                    │  │
│  │  ┌──────────────────────────────────────────────────────────────────┐ │  │
│  │  │  API Endpoints: /cameras, /events, /zones, /faces, /chat         │ │  │
│  │  └──────────────────────────────────────────────────────────────────┘ │  │
│  │  ┌────────────────────┐  ┌────────────────────┐  ┌─────────────────┐  │  │
│  │  │ Camera Process     │  │  Event Stream      │  │  Background     │  │  │
│  │  │ Manager            │  │  Manager (SSE)     │  │  Workers        │  │  │
│  │  └────────────────────┘  └────────────────────┘  └─────────────────┘  │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                              │ Internal REST                                │
│                              ▼                                               │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │              INTELLIGENCE SERVICE (Port 8001)                          │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────┐   │  │
│  │  │  LLM Client     │  │  RAG Pipeline   │  │  MCP Tools          │   │  │
│  │  │  (Groq/Ollama)  │  │  (ChromaDB)     │  │  (Query/Search)     │   │  │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────────┘   │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                              AI/ML LAYER                                     │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │            DRISHTI AI PROCESSOR (Per Camera Subprocess)                │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │  │
│  │  │  YOLOv8n    │  │  ByteTrack  │  │ InsightFace │  │  MediaPipe  │  │  │
│  │  │  Detector   │  │  Tracker    │  │ + FAISS     │  │  Posture    │  │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘  │  │
│  │                            │                                          │  │
│  │                            ▼                                          │  │
│  │  ┌────────────────────────────────────────────────────────────────┐  │  │
│  │  │  Zone Checker + Track State Manager + Event Generator          │  │  │
│  │  └────────────────────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                              DATA LAYER                                      │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌────────┐ │
│  │   OPENSEARCH    │  │    CHROMADB     │  │     MINIO       │  │ REDIS  │ │
│  │   (Events)      │  │   (Vectors)     │  │   (Media)       │  │ (Cache)│ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  └────────┘ │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                              INPUT LAYER                                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │  RTSP Cam   │  │  USB Webcam │  │  IP Camera  │  │  Video File │        │
│  │  (NVR/DVR)  │  │  (Local)    │  │  (HTTP)     │  │  (Testing)  │        │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘        │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Data Flow Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       DRISHTI DATA FLOW PIPELINE                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  STAGE 1: FRAME CAPTURE                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Video Source ──▶ Frame Extractor ──▶ Preprocessor                  │    │
│  │  Output: RGB Frame (640x480+), 30 FPS capture rate                  │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 2: OBJECT DETECTION                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Model: YOLOv8n.pt (6MB, 80 COCO classes)                           │    │
│  │  Output: [{bbox, class_name, class_id, confidence}, ...]            │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 3: OBJECT TRACKING                                                   │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Algorithm: ByteTrack (via supervision library)                     │    │
│  │  Output: [{track_id, bbox, velocity, age}, ...] - Persistent IDs    │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                    ┌─────────────────┴─────────────────┐                    │
│                    ▼                                   ▼                    │
│  STAGE 4a: FACE RECOGNITION            STAGE 4b: POSTURE DETECTION          │
│  ┌──────────────────────────────┐     ┌──────────────────────────────┐     │
│  │ Model: InsightFace buffalo_l │     │ Model: MediaPipe Pose        │     │
│  │ Index: FAISS (512-dim)       │     │ Detects: Standing, Sitting,  │     │
│  │ Output: face_id, name,       │     │ Walking, Running, Fallen     │     │
│  │         similarity, is_known │     │                              │     │
│  └──────────────────────────────┘     └──────────────────────────────┘     │
│                    │                                   │                    │
│                    └─────────────────┬─────────────────┘                    │
│                                      ▼                                       │
│  STAGE 5: ZONE CHECKING                                                     │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Zone Types & Severity:                                             │    │
│  │  • RESTRICTED: Immediate alert (Severity 9/10)                     │    │
│  │  • LOITERING: Alert after threshold time (Severity 5/10)           │    │
│  │  • COUNTING: Track entry/exit for analytics (Severity 2/10)        │    │
│  │  Algorithm: Point-in-polygon (track center vs zone polygon)        │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 6: EVENT GENERATION                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Event Types:                                                       │    │
│  │  • track_entry     - New track first confirmed                     │    │
│  │  • track_exit      - Track missing for >1 second                   │    │
│  │  • track_snapshot  - Periodic update (every 10 seconds)            │    │
│  │  • zone_violation  - Entry into restricted zone                    │    │
│  │  • loitering       - Exceeded time threshold in zone               │    │
│  │  • face_recognized - Known face identified                         │    │
│  │  • face_unknown    - Unknown face detected                         │    │
│  │  • anomaly         - Fall detected, extended stationary            │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 7: NATURAL LANGUAGE DESCRIPTION                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Each event gets human-readable description for LLM/RAG:            │    │
│  │  • "John Doe entered the lobby at 14:30 through main entrance"     │    │
│  │  • "Unknown person detected in server room (RESTRICTED ZONE)"      │    │
│  │  • "Person has been loitering in parking lot for 45 seconds"       │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                      │                                       │
│                                      ▼                                       │
│  STAGE 8: STORAGE & STREAMING                                               │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌───────────┐  │    │
│  │  │ OpenSearch  │  │  ChromaDB   │  │   MinIO     │  │   SSE     │  │    │
│  │  │ (Events)    │  │ (Vectors)   │  │ (Media)     │  │ (Stream)  │  │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Conversational Query Flow

```
User Query: "Show me all people in the last hour"
       │
       ▼
1. WebSocket ──▶ FastAPI Backend
       │
       ▼
2. Conversation Manager:
   • Parse intent: "historical_query"
   • Extract entities: class="person", time="last 1 hour"
       │
       ▼
3. RAG Engine:
   • Generate embedding of query
   • Search vector DB for semantically similar events
   • Retrieve detection logs from OpenSearch
       │
       ▼
4. MCP Server:
   • Provide tools: get_detections(class, time_range)
   • LLM calls tool with parameters
       │
       ▼
5. Local LLM (Groq/Ollama):
   • Receives: Query + Retrieved Data + Available Tools
   • Generates: Natural language response + Data payload
       │
       ▼
6. Format Response:
   • Text: "I found 8 people detected in the last hour..."
   • Data: [list of detection events with timestamps]
   • Images: Thumbnail previews
       │
       ▼
7. WebSocket ──▶ React Dashboard
       │
       ▼
User sees: Chat message + Visual timeline + Thumbnails
```

---

## 6. Expected Results and Discussion

### 6.1 Dashboard Interface

The system will provide a comprehensive React-based dashboard with the following features:

| Component | Expected Functionality |
|-----------|----------------------|
| **Live Camera Grid** | Display 2-4 camera feeds with real-time detection boxes and confidence scores |
| **Zone Editor** | Interactive polygon drawing tool for defining restricted, loitering, and counting zones |
| **Event Timeline** | Chronological view of all detected events with filtering by type, camera, and time |
| **Alert Panel** | Real-time notifications for zone violations and anomalies with severity indicators |
| **Face Manager** | Interface for registering faces, viewing recognized individuals, and managing whitelist |
| **Analytics Page** | Statistics on traffic patterns, zone occupancy, and detection summaries |

### 6.2 Conversational Chat Interface

Users will be able to interact with the surveillance system through natural language:

**Example Interaction:**
```
User: "What's happening at the main entrance right now?"

Drishti: "Currently, I see 2 people standing near the main entrance.
One person entered 30 seconds ago. Would you like to see the live feed?"

User: "Yes, show me"

Drishti: [Displays live feed with detection boxes]
"The person on the left has been there for 3 minutes.
Should I alert you if they remain for longer?"
```

### 6.3 Performance Metrics

| Metric | Expected Result |
|--------|----------------|
| Object Detection Accuracy | >90% mAP |
| Detection Speed | 20-30 FPS per camera |
| Query Response Time | <3 seconds |
| Tracking Stability | <10% ID switches |
| Face Recognition Accuracy | >85% |
| Storage Reduction | 99.5% vs raw video |
| Zone Alert Latency | <500ms |
| Concurrent Cameras | 2-4 (demo setup) |

### 6.4 User Experience Transformation

| Task | Before (Traditional) | After (Drishti) |
|------|---------------------|-----------------|
| Search for specific person | 30-45 min manual | 3 sec: "Show me John today" |
| Check current entrance activity | Switch cameras, watch | Ask: "Who's at entrance?" |
| Investigate alert | 10-15 min review | Ask: "What caused the alert?" |
| Count daily visitors | 1-2 hours manual | 3 sec: "How many people today?" |
| Training required | Days to weeks | <10 minutes |

### 6.5 Technical Deliverables

**Software Components:**
- FastAPI backend with SSE streaming
- React dashboard with live camera feeds
- YOLOv8 + ByteTrack detection/tracking pipeline
- InsightFace + FAISS face recognition system
- Local LLM integration (Groq/Ollama)
- RAG system with ChromaDB
- MCP server for tool calling
- OpenSearch event database
- MinIO media storage

**Documentation:**
- System architecture documentation
- API documentation (OpenAPI/Swagger)
- User manual
- Deployment guide

### 6.6 Privacy and Compliance

- 100% local processing - no cloud dependency
- GDPR compliant - data never leaves premises
- DPDP Act 2023 compliant - Indian privacy law
- Role-based access control for multi-user security
- Audit logs for all queries and access

---

## 7. Work Plan

### 7.1 Phase-Wise Implementation (12 Weeks)

| Week | Phase | Key Deliverables |
|------|-------|-----------------|
| **1-2** | Planning & Setup | Architecture design, environment setup, literature survey |
| **3-4** | Core AI Pipeline | YOLOv8 + ByteTrack integration, track state manager |
| **5** | Database & Storage | OpenSearch + ChromaDB + MinIO setup |
| **6** | Face & Zone Systems | InsightFace + FAISS, zone checker implementation |
| **7** | LLM Integration | Ollama/Groq setup, basic query handling |
| **8** | RAG & MCP | RAG pipeline, MCP tools for surveillance queries |
| **9** | Frontend Development | React dashboard, live feeds, chat interface |
| **10** | Integration | End-to-end integration, WebSocket streaming |
| **11** | Testing | Performance optimization, security testing |
| **12** | Documentation & Demo | User manual, deployment guide, final presentation |

### 7.2 Timeline Visualization

```
Week:    1   2   3   4   5   6   7   8   9   10  11  12
         ─────────────────────────────────────────────────
Planning ████████
Core AI          ████████
Database                 ████
Face/Zone                    ████
LLM                              ████
RAG/MCP                              ████
Frontend                                 ████
Integration                                  ████
Testing                                          ████
Docs/Demo                                            ████
```

### 7.3 Resource Requirements

**Hardware:**
- Development PC: RTX 3060/4060 (8GB+ VRAM)
- RAM: 16GB minimum, 32GB recommended
- Storage: 100GB SSD
- Cameras: 2 phones using IP Webcam app (for demo)

**Software (All Open Source):**
- Python 3.10+, Node.js 18+, Docker
- YOLOv8 (Ultralytics), InsightFace, MediaPipe
- Ollama (LLM), OpenSearch, ChromaDB
- FastAPI, React, Tailwind CSS

---

## 8. References

### Academic Papers

[1] A. B. Pawar and S. R. Sakhare, "Intelligence Video Surveillance Using Deep Learning," *International Journal of Advanced Research in Science*, vol. 11, no. 5, 2024.

[2] A. Wang, et al., "YOLOv10: Real-Time End-to-End Object Detection," in *Proc. NeurIPS*, 2024.

[3] H. T. Duong, et al., "Deep Learning-Based Anomaly Detection in Video Surveillance: A Survey," *IEEE Access*, May 2023.

[4] Y. Huang, et al., "A Survey on Retrieval-Augmented Text Generation for Large Language Models," *ACM Computing Surveys*, Apr. 2024.

### Industry Reports

[5] CheckVideo, "Natural Language Search in Video Surveillance: What It Is and Why It Matters," *CheckVideo Industry Report*, Aug. 2025.

[6] Fluendo Research, "Privacy-preserving AI video surveillance with edge intelligence," *Fluendo Blog*, June 2025.

### Technology References

[7] Anthropic, "Model Context Protocol (MCP) Specification," Nov. 2024. Available: https://modelcontextprotocol.io

[8] A. Sharma, "Local LLMs: The Future of Private AI Computing," *Dev.to*, Dec. 2024.

### Open Source Tools

[9] Ultralytics, "YOLOv8 Documentation," 2024. Available: https://github.com/ultralytics/ultralytics

[10] Ollama, "Get up and running with large language models locally," 2024. Available: https://ollama.ai

[11] OpenSearch Project, "OpenSearch Documentation," 2024. Available: https://opensearch.org

[12] ChromaDB, "The AI-native open-source embedding database," 2024. Available: https://www.trychroma.com

---

## Approval & Sign-Off

### Student Declaration

I hereby declare that the project titled **"Drishti: Real-time Object Tracking and Conversational AI for Intelligent Video Surveillance"** is our original work undertaken for the partial fulfillment of the degree of Bachelor of Technology.

| Field | Details |
|-------|---------|
| Student Name | ___________________ |
| Roll Number | ___________________ |
| Date | ___________________ |
| Signature | ___________________ |

---

### Project Guide Approval

| Field | Details |
|-------|---------|
| Name | ___________________ |
| Designation | ___________________ |
| Date | ___________________ |
| Signature | ___________________ |

---

### Head of Department Approval

| Field | Details |
|-------|---------|
| Name | ___________________ |
| Date | ___________________ |
| Signature | ___________________ |

---

**Drishti (दृष्टि) - Intelligent Vision for Modern Security**

*Version: 3.0 | Last Updated: January 2026*