# AI-Powered Smart Surveillance System - Basic Implementation
## Final Year Project Documentation

**Version:** 1.0 (Basic Implementation)
**Date:** January 6, 2026
**Author:** Raman
**Project Type:** AI + Computer Vision + Real-time Surveillance

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Component Breakdown](#component-breakdown)
4. [Data Flow Diagrams](#data-flow-diagrams)
5. [Technology Stack](#technology-stack)
6. [Database Schema](#database-schema)
7. [API Specifications](#api-specifications)
8. [Implementation Details](#implementation-details)
9. [Setup and Installation](#setup-and-installation)
10. [Deployment Guide](#deployment-guide)

---

## Project Overview

### Executive Summary

An AI-powered real-time surveillance system that processes video feeds from multiple camera sources (mobile phones for demo purposes), performs object detection using YOLO models, generates intelligent insights using local LLMs with RAG capabilities, and provides a real-time dashboard with alerts and detections.

### Key Features

- **Multi-Camera Support**: Stream from multiple phone cameras simultaneously
- **Real-time Object Detection**: YOLO-based detection (person, objects, pose)
- **Live Dashboard**: Real-time video feeds with bounding box overlays
- **Intelligent Alerts**: Context-aware alerts based on detection rules
- **🌟 Real-Time Conversational AI**: Have natural, multi-turn conversations with your surveillance system about live and recorded data
- **AI-Powered Chat**: Query detection logs using local LLM with RAG
- **Custom MCP Integration**: Model Context Protocol for enhanced LLM capabilities
- **Historical Analysis**: Search and analyze past detections
- **Annotation Pipeline**: Label data for model retraining

### Use Cases

- Smart surveillance for security
- Retail analytics (customer behavior tracking)
- Industrial safety monitoring
- Traffic management
- Crowd monitoring

---

## System Architecture

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          PRESENTATION LAYER                             │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                     Web Dashboard (React)                        │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌───────────┐ │  │
│  │  │ Live Feeds │  │  Alerts    │  │ Detection  │  │ AI Chat   │ │  │
│  │  │  + Boxes   │  │   Panel    │  │  History   │  │ Interface │ │  │
│  │  └────────────┘  └────────────┘  └────────────┘  └───────────┘ │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                            WebSocket (Real-time)
                            REST API (HTTP)
                                    │
┌─────────────────────────────────────────────────────────────────────────┐
│                         APPLICATION LAYER                               │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                FastAPI Backend Server (Python)                   │  │
│  │                                                                  │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌────────────────┐ │  │
│  │  │ WebSocket       │  │ REST API        │  │ Background     │ │  │
│  │  │ Manager         │  │ Endpoints       │  │ Workers        │ │  │
│  │  └─────────────────┘  └─────────────────┘  └────────────────┘ │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
                    ▼               ▼               ▼
┌─────────────────────────┐  ┌──────────────┐  ┌──────────────────────┐
│   AI/ML LAYER           │  │  MCP LAYER   │  │   DATA LAYER         │
│                         │  │              │  │                      │
│ ┌─────────────────────┐ │  │ ┌──────────┐ │  │ ┌──────────────────┐│
│ │ Video Processor     │ │  │ │  Custom  │ │  │ │   OpenSearch     ││
│ │ - Frame extraction  │ │  │ │   MCP    │ │  │ │   (Primary DB)   ││
│ │ - Preprocessing     │ │  │ │  Server  │ │  │ │                  ││
│ └─────────────────────┘ │  │ └──────────┘ │  │ │ - Detection logs ││
│                         │  │      │       │  │ │ - Camera metadata││
│ ┌─────────────────────┐ │  │      ▼       │  │ │ - Alerts         ││
│ │ YOLO Detection      │ │  │ ┌──────────┐ │  │ │ - User sessions  ││
│ │ - YOLOv8/v9/v10     │ │  │ │   LLM    │ │  │ └──────────────────┘│
│ │ - Person detection  │ │  │ │ (Ollama/ │ │  │                      │
│ │ - Object detection  │ │  │ │  vLLM)   │ │  │ ┌──────────────────┐│
│ │ - Pose estimation   │ │  │ └──────────┘ │  │ │   Vector DB      ││
│ └─────────────────────┘ │  │      │       │  │ │  (ChromaDB/      ││
│                         │  │      ▼       │  │ │   Qdrant)        ││
│ ┌─────────────────────┐ │  │ ┌──────────┐ │  │ │                  ││
│ │ Alert Engine        │ │  │ │   RAG    │ │  │ │ - Embeddings     ││
│ │ - Rule evaluation   │ │  │ │ Pipeline │ │  │ │ - Semantic search││
│ │ - Threat scoring    │ │  │ └──────────┘ │  │ └──────────────────┘│
│ └─────────────────────┘ │  │              │  │                      │
│                         │  │              │  │                      │
│ ┌─────────────────────┐ │  │              │  │                      │
│ │ Annotation Service  │ │  │              │  │                      │
│ │ - Manual labeling   │ │  │              │  │                      │
│ │ - Model retraining  │ │  │              │  │                      │
│ └─────────────────────┘ │  │              │  │                      │
└─────────────────────────┘  └──────────────┘  └──────────────────────┘
                                                           │
┌─────────────────────────────────────────────────────────────────────────┐
│                          INPUT LAYER                                    │
│                                                                         │
│  📱 Phone Camera 1          📱 Phone Camera 2         📱 Phone Camera 3│
│  (IP Webcam/Browser)        (IP Webcam/Browser)       (IP Webcam/Browser)│
│         │                           │                          │        │
│         └───────────────────────────┴──────────────────────────┘        │
│                              HTTP/WebSocket                             │
└─────────────────────────────────────────────────────────────────────────┘
```

### Component Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        BACKEND SERVICES                             │
│                                                                     │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                    FastAPI Application                     │   │
│  │                                                            │   │
│  │  main.py                                                   │   │
│  │  ├── /api/v1/                                             │   │
│  │  │   ├── cameras/        (Camera management)              │   │
│  │  │   ├── detections/     (Detection queries)              │   │
│  │  │   ├── alerts/         (Alert management)               │   │
│  │  │   ├── chat/           (LLM chat interface)             │   │
│  │  │   └── annotations/    (Annotation workflow)            │   │
│  │  │                                                         │   │
│  │  ├── /ws/                                                  │   │
│  │  │   ├── /stream         (Video streaming)                │   │
│  │  │   ├── /detections     (Real-time detections)           │   │
│  │  │   └── /alerts         (Real-time alerts)               │   │
│  │  │                                                         │   │
│  │  └── /mcp/                                                 │   │
│  │      └── /tools           (MCP tool endpoints)            │   │
│  └────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                   Background Workers                       │   │
│  │                                                            │   │
│  │  video_processor.py                                        │   │
│  │  ├── CameraStreamManager                                   │   │
│  │  ├── FrameExtractor                                        │   │
│  │  └── VideoBuffer                                           │   │
│  │                                                            │   │
│  │  detection_engine.py                                       │   │
│  │  ├── YOLODetector                                          │   │
│  │  ├── PersonDetector                                        │   │
│  │  ├── ObjectDetector                                        │   │
│  │  └── PoseEstimator                                         │   │
│  │                                                            │   │
│  │  alert_engine.py                                           │   │
│  │  ├── RuleEvaluator                                         │   │
│  │  ├── ThreatScorer                                          │   │
│  │  └── AlertDispatcher                                       │   │
│  │                                                            │   │
│  │  llm_service.py                                            │   │
│  │  ├── OllamaClient / vLLMClient                            │   │
│  │  ├── PromptManager                                         │   │
│  │  └── ResponseParser                                        │   │
│  │                                                            │   │
│  │  rag_engine.py                                             │   │
│  │  ├── EmbeddingGenerator                                    │   │
│  │  ├── VectorStore (ChromaDB/Qdrant)                        │   │
│  │  └── RetrievalAugmentor                                    │   │
│  │                                                            │   │
│  │  mcp_server.py                                             │   │
│  │  ├── MCPToolRegistry                                       │   │
│  │  ├── DatabaseQueryTool                                     │   │
│  │  ├── DetectionSearchTool                                   │   │
│  │  └── CameraStatusTool                                      │   │
│  └────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                        FRONTEND APPLICATION                         │
│                                                                     │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                      React Application                     │   │
│  │                                                            │   │
│  │  src/                                                      │   │
│  │  ├── components/                                           │   │
│  │  │   ├── Dashboard/                                        │   │
│  │  │   │   ├── CameraGrid.jsx                               │   │
│  │  │   │   ├── LiveFeed.jsx                                 │   │
│  │  │   │   ├── DetectionOverlay.jsx                         │   │
│  │  │   │   └── AlertPanel.jsx                               │   │
│  │  │   │                                                     │   │
│  │  │   ├── Chat/                                             │   │
│  │  │   │   ├── ChatInterface.jsx                            │   │
│  │  │   │   ├── MessageList.jsx                              │   │
│  │  │   │   └── InputBox.jsx                                 │   │
│  │  │   │                                                     │   │
│  │  │   ├── History/                                          │   │
│  │  │   │   ├── DetectionHistory.jsx                         │   │
│  │  │   │   ├── SearchFilters.jsx                            │   │
│  │  │   │   └── Timeline.jsx                                 │   │
│  │  │   │                                                     │   │
│  │  │   └── Annotation/                                       │   │
│  │  │       ├── AnnotationTool.jsx                           │   │
│  │  │       ├── BoundingBoxEditor.jsx                        │   │
│  │  │       └── LabelSelector.jsx                            │   │
│  │  │                                                         │   │
│  │  ├── services/                                             │   │
│  │  │   ├── websocket.service.js                             │   │
│  │  │   ├── api.service.js                                   │   │
│  │  │   └── storage.service.js                               │   │
│  │  │                                                         │   │
│  │  ├── hooks/                                                │   │
│  │  │   ├── useWebSocket.js                                  │   │
│  │  │   ├── useDetections.js                                 │   │
│  │  │   └── useCamera.js                                     │   │
│  │  │                                                         │   │
│  │  └── store/                                                │   │
│  │      ├── cameras.slice.js                                 │   │
│  │      ├── detections.slice.js                              │   │
│  │      └── alerts.slice.js                                  │   │
│  └────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Component Breakdown

### 1. Input Layer (Camera Sources)

#### 1.1 Phone Camera Streaming

**Component:** `CameraStreamManager`

**Purpose:** Capture and stream video from mobile phone cameras to the backend server.

**Implementation Options:**

**Option A: IP Webcam App (Recommended for Demo)**
```
Phone → IP Webcam App → HTTP Stream → Backend
Stream URL: http://<phone-ip>:8080/video
Protocol: MJPEG over HTTP
```

**Option B: Custom Web App**
```
Phone → Browser → WebRTC → Backend
Uses: getUserMedia() API
Protocol: WebRTC
```

**Features:**
- Multi-camera support (up to 10 simultaneous streams)
- Auto-reconnection on network issues
- Stream health monitoring
- Configurable resolution and FPS

**Configuration:**
```json
{
  "camera_id": "phone_1",
  "stream_url": "http://192.168.1.100:8080/video",
  "name": "Front Entrance",
  "resolution": "1280x720",
  "fps": 15,
  "location": "Building A - Entrance"
}
```

---

### 2. Application Layer (Backend)

#### 2.1 FastAPI Server

**Component:** `main.py`

**Purpose:** Main application server handling HTTP and WebSocket connections.

**Key Features:**
- RESTful API endpoints
- WebSocket for real-time communication
- CORS configuration for frontend
- Request validation with Pydantic
- Error handling and logging

**Structure:**
```python
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Surveillance System",
    version="1.0.0",
    description="Real-time video surveillance with AI detection"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
from api.v1 import cameras, detections, alerts, chat, annotations
app.include_router(cameras.router, prefix="/api/v1/cameras", tags=["cameras"])
app.include_router(detections.router, prefix="/api/v1/detections", tags=["detections"])
app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["alerts"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])
app.include_router(annotations.router, prefix="/api/v1/annotations", tags=["annotations"])
```

---

#### 2.2 Video Processing Pipeline

**Component:** `video_processor.py`

**Purpose:** Handle incoming video streams, extract frames, and prepare for detection.

**Process Flow:**
```
Video Stream → Frame Extractor → Frame Buffer → Preprocessor → Detection Engine
```

**Key Classes:**

**CameraStreamManager:**
```python
class CameraStreamManager:
    def __init__(self, camera_config):
        self.camera_id = camera_config['camera_id']
        self.stream_url = camera_config['stream_url']
        self.cap = None
        self.running = False

    def start_stream(self):
        """Initialize video capture from camera"""
        self.cap = cv2.VideoCapture(self.stream_url)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Minimize latency
        self.running = True

    def get_frame(self):
        """Extract single frame from stream"""
        ret, frame = self.cap.read()
        if ret:
            return frame
        return None
```

**FrameExtractor:**
```python
class FrameExtractor:
    def __init__(self, target_fps=10):
        self.target_fps = target_fps
        self.frame_interval = 1.0 / target_fps
        self.last_frame_time = 0

    def should_process_frame(self):
        """Throttle frame processing to target FPS"""
        current_time = time.time()
        if current_time - self.last_frame_time >= self.frame_interval:
            self.last_frame_time = current_time
            return True
        return False

    def preprocess(self, frame):
        """Prepare frame for detection"""
        # Resize to model input size
        resized = cv2.resize(frame, (640, 640))
        # Convert BGR to RGB
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        return rgb
```

---

#### 2.3 AI Detection Engine

**Component:** `detection_engine.py`

**Purpose:** Run YOLO models on frames to detect objects, people, and poses.

**Models Used:**
- **YOLOv8n** - Lightweight, fast detection (primary)
- **YOLOv8m** - Medium accuracy (optional upgrade)
- **YOLOv8-pose** - Human pose estimation (optional)

**YOLODetector Class:**
```python
from ultralytics import YOLO

class YOLODetector:
    def __init__(self, model_path='yolov8n.pt'):
        self.model = YOLO(model_path)
        self.classes = self.model.names

    def detect(self, frame):
        """Run detection on single frame"""
        results = self.model(frame, conf=0.5, iou=0.45)

        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                detection = {
                    'bbox': box.xyxy[0].cpu().numpy().tolist(),  # [x1, y1, x2, y2]
                    'confidence': float(box.conf[0]),
                    'class_id': int(box.cls[0]),
                    'class_name': self.classes[int(box.cls[0])],
                    'timestamp': int(time.time() * 1000)
                }
                detections.append(detection)

        return {
            'frame_id': str(uuid.uuid4()),
            'detections': detections,
            'count': len(detections),
            'timestamp': int(time.time() * 1000)
        }
```

**Supported Detection Classes:**
```python
YOLO_CLASSES = {
    0: 'person',
    1: 'bicycle',
    2: 'car',
    # ... 80 COCO classes
    15: 'cat',
    16: 'dog',
    24: 'backpack',
    26: 'handbag',
    # etc.
}
```

---

#### 2.4 Alert Engine

**Component:** `alert_engine.py`

**Purpose:** Evaluate detection results against rules and generate alerts.

**Rule Types:**

**1. Zone-based Rules:**
```python
{
    "rule_id": "restricted_area_1",
    "type": "zone_intrusion",
    "zone": {
        "x1": 0, "y1": 0,
        "x2": 200, "y2": 300
    },
    "trigger_class": "person",
    "severity": "high",
    "message": "Person detected in restricted area"
}
```

**2. Object-based Rules:**
```python
{
    "rule_id": "unattended_bag",
    "type": "stationary_object",
    "trigger_class": "backpack",
    "duration_threshold": 60,  # seconds
    "severity": "medium",
    "message": "Unattended bag detected"
}
```

**3. Count-based Rules:**
```python
{
    "rule_id": "crowd_alert",
    "type": "object_count",
    "trigger_class": "person",
    "count_threshold": 10,
    "severity": "medium",
    "message": "Crowd detected"
}
```

**RuleEvaluator Class:**
```python
class RuleEvaluator:
    def __init__(self):
        self.rules = self.load_rules()
        self.state = {}  # Track object states

    def evaluate(self, camera_id, detections):
        """Evaluate all rules against detections"""
        alerts = []

        for rule in self.rules:
            if rule['type'] == 'zone_intrusion':
                alert = self._check_zone_intrusion(rule, detections)
            elif rule['type'] == 'object_count':
                alert = self._check_object_count(rule, detections)
            elif rule['type'] == 'stationary_object':
                alert = self._check_stationary_object(rule, detections)

            if alert:
                alerts.append({
                    'alert_id': str(uuid.uuid4()),
                    'camera_id': camera_id,
                    'rule_id': rule['rule_id'],
                    'severity': rule['severity'],
                    'message': rule['message'],
                    'timestamp': int(time.time() * 1000),
                    'detections': alert['detections']
                })

        return alerts
```

---

#### 2.5 LLM Service (Local)

**Component:** `llm_service.py`

**Purpose:** Provide natural language interface to query detection logs and get insights.

**Local Model Options:**

**Option A: Ollama (Recommended)**
```python
import requests

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url
        self.model = "llama3:8b"  # or mistral, codellama, etc.

    def generate(self, prompt, context=None):
        """Generate response from local LLM"""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "context": context
        }

        response = requests.post(
            f"{self.base_url}/api/generate",
            json=payload
        )

        return response.json()['response']
```

**Option B: vLLM (Higher Performance)**
```python
from vllm import LLM, SamplingParams

class vLLMClient:
    def __init__(self, model_name="meta-llama/Llama-3-8B"):
        self.llm = LLM(model=model_name)
        self.sampling_params = SamplingParams(
            temperature=0.7,
            top_p=0.95,
            max_tokens=512
        )

    def generate(self, prompt):
        """Generate response using vLLM"""
        outputs = self.llm.generate([prompt], self.sampling_params)
        return outputs[0].outputs[0].text
```

**Prompt Templates:**
```python
QUERY_TEMPLATE = """
You are an AI assistant helping analyze surveillance system data.

Context from detection logs:
{context}

User question: {question}

Provide a clear, concise answer based on the detection data.
"""

ALERT_SUMMARY_TEMPLATE = """
Summarize the following security alerts:

{alerts}

Provide:
1. Total alerts by severity
2. Most common alert types
3. Recommendations
"""
```

---

#### 2.6 RAG Engine

**Component:** `rag_engine.py`

**Purpose:** Enable semantic search over detection logs using vector embeddings.

**Architecture:**
```
Detection Log → Embedding Model → Vector DB → Semantic Search → LLM Context
```

**Components:**

**Embedding Generator:**
```python
from sentence_transformers import SentenceTransformer

class EmbeddingGenerator:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)

    def generate_embedding(self, text):
        """Generate vector embedding for text"""
        return self.model.encode(text).tolist()

    def embed_detection_log(self, log):
        """Convert detection log to searchable text"""
        text = f"""
        Camera: {log['camera_id']}
        Time: {log['timestamp']}
        Detections: {', '.join([d['class_name'] for d in log['detections']])}
        Count: {len(log['detections'])}
        Alerts: {log.get('alerts', [])}
        """
        return self.generate_embedding(text)
```

**Vector Store (ChromaDB Example):**
```python
import chromadb

class VectorStore:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection(
            name="detection_logs",
            metadata={"hnsw:space": "cosine"}
        )

    def add_log(self, log_id, embedding, metadata):
        """Store detection log embedding"""
        self.collection.add(
            ids=[log_id],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def search(self, query_embedding, top_k=5):
        """Search for similar detection logs"""
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        return results
```

**RAG Pipeline:**
```python
class RAGEngine:
    def __init__(self, llm_client, embedding_gen, vector_store):
        self.llm = llm_client
        self.embeddings = embedding_gen
        self.vector_db = vector_store

    def query(self, user_question):
        """Answer question using RAG"""
        # 1. Generate query embedding
        query_embedding = self.embeddings.generate_embedding(user_question)

        # 2. Retrieve relevant logs
        results = self.vector_db.search(query_embedding, top_k=5)

        # 3. Build context
        context = "\n\n".join([
            f"Log {i+1}: {result['metadata']}"
            for i, result in enumerate(results['metadatas'][0])
        ])

        # 4. Generate answer
        prompt = QUERY_TEMPLATE.format(
            context=context,
            question=user_question
        )

        answer = self.llm.generate(prompt)

        return {
            'answer': answer,
            'sources': results['ids'][0]
        }
```

---

#### 2.6.5 Real-Time Conversational AI Interface

**Component:** `conversational_ai.py`

**Purpose:** Enable natural, multi-turn conversations with the surveillance system about both live and historical data.

**🌟 Core Innovation:** Unlike traditional query systems, this provides a ChatGPT-like experience where you can have ongoing conversations about your surveillance data in real-time.

**Key Capabilities:**

1. **Live Data Conversations** - Talk about what's happening RIGHT NOW
2. **Context Awareness** - AI remembers previous messages in the conversation
3. **Multi-Turn Dialogue** - Ask follow-up questions naturally
4. **Proactive Insights** - AI suggests relevant information
5. **Real-Time Streaming** - Updates conversation as new detections occur

**Architecture:**
```
User Message
     │
     ▼
┌─────────────────────────────────────────────────────────┐
│  Conversation Manager                                   │
│  • Maintain chat history                                │
│  • Track conversation context                           │
│  • Manage session state                                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Intent Classifier    │
         │  • Live query?        │
         │  • Historical query?  │
         │  • Analysis request?  │
         │  • Follow-up?         │
         └───────────┬───────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
┌────────────────┐      ┌──────────────────┐
│ Live Data      │      │ Historical Data  │
│ Retrieval      │      │ Retrieval (RAG)  │
│                │      │                  │
│ • Current      │      │ • Vector search  │
│   detections   │      │ • Time-based     │
│ • Active       │      │   queries        │
│   cameras      │      │ • Pattern        │
│ • Recent       │      │   analysis       │
│   alerts       │      │                  │
└────────┬───────┘      └────────┬─────────┘
         │                       │
         └───────────┬───────────┘
                     │
                     ▼
         ┌──────────────────────┐
         │  Context Builder     │
         │  • Combine live +    │
         │    historical data   │
         │  • Add conversation  │
         │    history           │
         │  • Format for LLM    │
         └──────────┬───────────┘
                    │
                    ▼
         ┌──────────────────────┐
         │  LLM Generation      │
         │  (Ollama/vLLM)       │
         │  • Natural response  │
         │  • Citations         │
         │  • Suggestions       │
         └──────────┬───────────┘
                    │
                    ▼
         ┌──────────────────────┐
         │  Response Formatter  │
         │  • Add timestamps    │
         │  • Add source links  │
         │  • Format detections │
         └──────────┬───────────┘
                    │
                    ▼
              User Interface
```

**Implementation:**

**Conversation Manager:**
```python
from datetime import datetime
import uuid

class ConversationManager:
    def __init__(self, llm_client, rag_engine, mcp_server, websocket_manager):
        self.llm = llm_client
        self.rag = rag_engine
        self.mcp = mcp_server
        self.ws = websocket_manager
        self.sessions = {}  # Store active conversation sessions

    def create_session(self, user_id):
        """Create new conversation session"""
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            'user_id': user_id,
            'created_at': datetime.now(),
            'messages': [],
            'context': {},
            'active': True
        }
        return session_id

    async def process_message(self, session_id, user_message):
        """Process user message and generate response"""
        session = self.sessions[session_id]

        # Add user message to history
        session['messages'].append({
            'role': 'user',
            'content': user_message,
            'timestamp': datetime.now()
        })

        # Classify intent
        intent = self.classify_intent(user_message, session['messages'])

        # Retrieve relevant data
        if intent['type'] == 'live':
            data = await self.get_live_data(intent)
        elif intent['type'] == 'historical':
            data = await self.get_historical_data(intent)
        elif intent['type'] == 'analysis':
            data = await self.analyze_patterns(intent)
        else:  # follow-up
            data = await self.get_contextual_data(intent, session['context'])

        # Build conversation context
        context = self.build_context(
            conversation_history=session['messages'],
            data=data,
            intent=intent
        )

        # Generate response
        response = await self.generate_response(context, user_message)

        # Add AI response to history
        session['messages'].append({
            'role': 'assistant',
            'content': response,
            'timestamp': datetime.now(),
            'sources': data.get('sources', [])
        })

        # Update session context
        session['context'] = {
            'last_intent': intent,
            'last_data': data,
            'active_cameras': data.get('cameras', []),
            'time_range': data.get('time_range', None)
        }

        return response

    def classify_intent(self, message, history):
        """Classify user intent using LLM"""
        prompt = f"""
        Classify the following user message intent:

        Message: "{message}"

        Previous conversation:
        {self._format_history(history[-3:])}  # Last 3 messages

        Classify as one of:
        - live: Asking about current/recent detections (e.g., "what's happening now?")
        - historical: Asking about past data (e.g., "show me yesterday's alerts")
        - analysis: Requesting pattern analysis (e.g., "are there any trends?")
        - follow-up: Follow-up to previous question

        Extract:
        - time_range: If mentioned (e.g., "last hour", "today", "yesterday")
        - cameras: Which cameras (e.g., "camera 1", "all cameras")
        - object_type: What objects (e.g., "people", "vehicles")

        Respond in JSON format.
        """

        response = self.llm.generate(prompt)
        return json.loads(response)

    async def get_live_data(self, intent):
        """Get real-time data from active cameras"""
        # Get current detections from last 5 minutes
        current_time = int(time.time() * 1000)
        five_min_ago = current_time - (5 * 60 * 1000)

        # Use MCP to query recent detections
        live_detections = await self.mcp.query_detections(
            camera_id=intent.get('cameras', 'all'),
            start_time=five_min_ago,
            end_time=current_time,
            object_class=intent.get('object_type')
        )

        # Get active camera status
        camera_status = await self.mcp.get_camera_status()

        # Get recent alerts (last 10 minutes)
        recent_alerts = await self.mcp.get_alerts(
            time_range='10m',
            severity=None
        )

        return {
            'type': 'live',
            'detections': live_detections,
            'cameras': camera_status,
            'alerts': recent_alerts,
            'timestamp': current_time,
            'sources': [d['log_id'] for d in live_detections['logs']]
        }

    async def get_historical_data(self, intent):
        """Get historical data using RAG"""
        # Parse time range
        time_range = self.parse_time_range(intent.get('time_range', 'today'))

        # Query database
        historical_data = await self.mcp.query_detections(
            camera_id=intent.get('cameras', 'all'),
            start_time=time_range['start'],
            end_time=time_range['end'],
            object_class=intent.get('object_type')
        )

        # Use RAG for semantic search
        rag_results = self.rag.query(intent['original_query'])

        return {
            'type': 'historical',
            'detections': historical_data,
            'rag_results': rag_results,
            'time_range': time_range,
            'sources': rag_results['sources']
        }

    def build_context(self, conversation_history, data, intent):
        """Build rich context for LLM"""
        # Format conversation history
        history_text = "\n".join([
            f"{msg['role'].upper()}: {msg['content']}"
            for msg in conversation_history[-5:]  # Last 5 messages
        ])

        # Format data
        if data['type'] == 'live':
            data_text = f"""
            LIVE DATA (Last 5 minutes):

            Active Cameras: {len(data['cameras']['cameras'])}
            {self._format_cameras(data['cameras'])}

            Recent Detections: {data['detections']['total']}
            {self._format_detections(data['detections']['logs'][:10])}

            Active Alerts: {len(data['alerts'])}
            {self._format_alerts(data['alerts'][:5])}

            Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
        else:
            data_text = f"""
            HISTORICAL DATA:

            Time Range: {data['time_range']['start_str']} to {data['time_range']['end_str']}

            Total Detections: {data['detections']['total']}
            {self._format_detections(data['detections']['logs'][:10])}

            RAG Results:
            {data['rag_results']['answer']}
            """

        context = {
            'system': 'You are an intelligent surveillance AI assistant. Provide clear, concise answers about camera detections and security events. Always cite specific timestamps and camera IDs.',
            'conversation_history': history_text,
            'data': data_text,
            'intent': intent
        }

        return context

    async def generate_response(self, context, user_message):
        """Generate natural language response"""
        prompt = f"""
        {context['system']}

        CONVERSATION HISTORY:
        {context['conversation_history']}

        AVAILABLE DATA:
        {context['data']}

        USER QUESTION: {user_message}

        Provide a helpful, conversational response. Include:
        1. Direct answer to the question
        2. Relevant details (timestamps, camera IDs, object counts)
        3. Any notable patterns or insights
        4. Follow-up suggestions if relevant

        Keep response concise but informative.
        """

        response = self.llm.generate(prompt)
        return response

    def _format_detections(self, detections):
        """Format detections for context"""
        formatted = []
        for det in detections[:5]:  # Top 5
            formatted.append(
                f"  • {det['timestamp']}: Camera {det['camera_id']} - "
                f"{len(det['detections'])} objects detected "
                f"({', '.join(set([d['class_name'] for d in det['detections']]))})"
            )
        return "\n".join(formatted)

    def _format_cameras(self, camera_data):
        """Format camera status"""
        formatted = []
        for cam in camera_data['cameras']:
            status_icon = "🟢" if cam['status'] == 'active' else "🔴"
            formatted.append(
                f"  {status_icon} {cam['name']} (Camera {cam['camera_id']}) - "
                f"{cam['fps']} FPS"
            )
        return "\n".join(formatted)

    def _format_alerts(self, alerts):
        """Format alerts"""
        formatted = []
        for alert in alerts:
            severity_icon = {"low": "ℹ️", "medium": "⚠️", "high": "🚨", "critical": "🔴"}
            icon = severity_icon.get(alert['severity'], "•")
            formatted.append(
                f"  {icon} {alert['message']} - Camera {alert['camera_id']} "
                f"at {alert['timestamp']}"
            )
        return "\n".join(formatted)
```

**Example Conversations:**

**Conversation 1: Live Monitoring**
```
User: "What's happening right now on all cameras?"

AI: "Currently monitoring 3 active cameras. In the last 5 minutes:

🟢 Camera 1 (Front Entrance) - 15 FPS
   • 7 people detected
   • 2 vehicles detected

🟢 Camera 2 (Lobby) - 15 FPS
   • 12 people detected
   • 1 unattended bag alert ⚠️

🟢 Camera 3 (Parking) - 15 FPS
   • 5 vehicles detected

⚠️ Active Alert: Unattended bag detected in lobby (Camera 2) at 14:23:15

Would you like me to show you the footage from Camera 2?"

User: "Yes, and has anyone approached that bag?"

AI: "Looking at Camera 2 detections since the bag was first detected...

The bag appeared at 14:23:15. Since then:
• 14:23:20 - 1 person walked past (2m away)
• 14:24:10 - 2 people walked past (3m away)
• 14:25:00 - No one has directly approached the bag

The bag has been stationary for 2 minutes now. Would you like me to:
1. Send a high-priority alert to security?
2. Continue monitoring?
3. Show the person who left the bag?"
```

**Conversation 2: Historical Analysis**
```
User: "How busy was the entrance yesterday afternoon?"

AI: "Analyzing Front Entrance (Camera 1) data for yesterday 12:00 PM - 6:00 PM:

📊 Summary:
• Total people detected: 142
• Peak hour: 3:00-4:00 PM (37 people)
• Average crowd size: 23 people/hour
• Busiest time: 3:42 PM (8 people simultaneously)

📈 Hourly Breakdown:
• 12-1 PM: 18 people
• 1-2 PM: 21 people
• 2-3 PM: 25 people
• 3-4 PM: 37 people (Peak 🔺)
• 4-5 PM: 24 people
• 5-6 PM: 17 people

Notable: Traffic increased 48% during 3-4 PM. This is consistent with typical afternoon patterns."

User: "Were there any alerts during peak time?"

AI: "Yes, during the peak hour (3-4 PM yesterday), there were 2 alerts:

⚠️ 3:15 PM - Crowd size exceeded threshold (6+ people gathered)
   • Duration: 8 minutes
   • Location: Main entrance

ℹ️ 3:42 PM - Extended dwell time (person standing for 5+ min)
   • Person appeared to be waiting
   • No security concern

Both alerts resolved without intervention. The crowd was likely from a scheduled event or shift change. Should I check the calendar for scheduled events?"
```

**Conversation 3: Pattern Recognition**
```
User: "Are there any unusual patterns today?"

AI: "Analyzing today's patterns across all cameras... 🔍

✅ Normal Patterns:
• Morning traffic peak (8-9 AM): ✓ As expected
• Lunch traffic (12-1 PM): ✓ Typical levels
• Camera uptime: ✓ All cameras 100%

⚠️ Unusual Patterns Detected:

1. Camera 3 (Parking Lot):
   • Vehicle count down 35% vs. average
   • Only 12 vehicles vs. usual 18-20
   • Possible reason: Holiday or event?

2. Camera 2 (Lobby):
   • 3 unattended bag alerts (vs. usual 0-1)
   • All resolved within 5 minutes
   • Increased visitor traffic noted

3. Timing Anomaly:
   • Afternoon peak came 30 min earlier (2:30 PM vs. 3:00 PM)
   • Could indicate schedule change

🤔 Recommendation: The reduced parking + early peak suggests possible event or early closure. Should I check recent announcements?"
```

**Real-Time Streaming Feature:**

```python
class RealtimeConversationStreamer:
    """Stream live updates to ongoing conversation"""

    def __init__(self, conversation_manager, websocket_manager):
        self.conv_mgr = conversation_manager
        self.ws = websocket_manager

    async def start_live_monitoring(self, session_id, criteria):
        """Start streaming relevant updates to conversation"""
        session = self.conv_mgr.sessions[session_id]

        # Subscribe to detection events matching criteria
        async for detection in self.ws.subscribe_detections(criteria):
            # Check if relevant to current conversation
            if self.is_relevant(detection, session['context']):
                # Generate update message
                update = f"""
                🔴 LIVE UPDATE:
                {detection['camera_id']} just detected {len(detection['detections'])} objects
                {self._format_detection(detection)}
                """

                # Send to user via WebSocket
                await self.ws.emit('conversation_update', {
                    'session_id': session_id,
                    'message': update,
                    'detection': detection
                })

    def is_relevant(self, detection, context):
        """Check if detection is relevant to current conversation"""
        # If user asked about specific camera
        if 'active_cameras' in context:
            if detection['camera_id'] not in context['active_cameras']:
                return False

        # If user asked about specific object type
        if 'object_filter' in context:
            detected_types = [d['class_name'] for d in detection['detections']]
            if context['object_filter'] not in detected_types:
                return False

        return True
```

**Proactive Insights:**

```python
class ProactiveInsights:
    """Generate proactive insights during conversations"""

    def __init__(self, llm_client, pattern_analyzer):
        self.llm = llm_client
        self.analyzer = pattern_analyzer

    async def suggest_insights(self, session):
        """Suggest relevant insights based on conversation"""
        context = session['context']

        # Analyze current conversation topic
        topic = self._extract_topic(session['messages'])

        # Generate insights
        insights = []

        # Check for patterns
        if topic == 'crowd_monitoring':
            pattern = await self.analyzer.analyze_crowd_patterns(
                time_range='7days'
            )
            if pattern['anomaly_detected']:
                insights.append({
                    'type': 'pattern',
                    'message': f"💡 Insight: I noticed crowd sizes are {pattern['change']}% higher than usual this week. This trend started on {pattern['start_date']}."
                })

        # Check for upcoming events
        if topic == 'future_planning':
            upcoming = await self.analyzer.predict_busy_periods()
            insights.append({
                'type': 'prediction',
                'message': f"📅 Prediction: Based on historical data, expect high traffic tomorrow between {upcoming['peak_hours']}."
            })

        return insights
```

**Integration with Dashboard:**

The conversational AI is accessible via:

1. **Chat Panel** - Dedicated chat interface in dashboard
2. **Voice Commands** (Optional) - Speech-to-text for hands-free operation
3. **Mobile App** - Chat on-the-go
4. **API** - Integrate with other systems

**Benefits:**

✅ **10x Faster Information Retrieval** - Ask questions instead of searching
✅ **Context-Aware Responses** - AI remembers your conversation
✅ **Live Updates** - Get notifications during conversation
✅ **Natural Language** - No need to learn query syntax
✅ **Proactive Assistance** - AI suggests relevant insights
✅ **Multi-Turn Dialogue** - Have natural back-and-forth conversations

---

#### 2.7 Custom MCP Server

**Component:** `mcp_server.py`

**Purpose:** Expose database and system functionality as tools for LLM to use.

**MCP Architecture:**
```
LLM Request → MCP Server → Tool Execution → Database/API → Response → LLM
```

**Tool Definitions:**

**1. Query Detections Tool:**
```python
{
    "name": "query_detections",
    "description": "Search detection logs by camera, time range, and object type",
    "parameters": {
        "type": "object",
        "properties": {
            "camera_id": {
                "type": "string",
                "description": "Camera ID (e.g., 'phone_1')"
            },
            "start_time": {
                "type": "integer",
                "description": "Start timestamp (milliseconds)"
            },
            "end_time": {
                "type": "integer",
                "description": "End timestamp (milliseconds)"
            },
            "object_class": {
                "type": "string",
                "description": "Object class to filter (e.g., 'person', 'car')"
            }
        },
        "required": ["camera_id"]
    }
}
```

**2. Get Camera Status Tool:**
```python
{
    "name": "get_camera_status",
    "description": "Get current status and stats for all cameras",
    "parameters": {
        "type": "object",
        "properties": {}
    }
}
```

**3. Get Alerts Tool:**
```python
{
    "name": "get_alerts",
    "description": "Retrieve recent alerts with optional severity filter",
    "parameters": {
        "type": "object",
        "properties": {
            "severity": {
                "type": "string",
                "enum": ["low", "medium", "high", "critical"],
                "description": "Filter by severity"
            },
            "limit": {
                "type": "integer",
                "description": "Maximum number of alerts to return"
            }
        }
    }
}
```

**MCP Server Implementation:**
```python
class MCPServer:
    def __init__(self, db_client):
        self.db = db_client
        self.tools = self._register_tools()

    def _register_tools(self):
        """Register all available tools"""
        return {
            'query_detections': self.query_detections,
            'get_camera_status': self.get_camera_status,
            'get_alerts': self.get_alerts,
            'analyze_pattern': self.analyze_pattern
        }

    async def execute_tool(self, tool_name, parameters):
        """Execute a tool by name"""
        if tool_name not in self.tools:
            raise ValueError(f"Unknown tool: {tool_name}")

        tool_func = self.tools[tool_name]
        result = await tool_func(**parameters)
        return result

    async def query_detections(self, camera_id, start_time=None,
                               end_time=None, object_class=None):
        """Query detection logs from OpenSearch"""
        query = {
            "bool": {
                "must": [
                    {"term": {"camera_id": camera_id}}
                ]
            }
        }

        if start_time and end_time:
            query["bool"]["must"].append({
                "range": {
                    "timestamp": {
                        "gte": start_time,
                        "lte": end_time
                    }
                }
            })

        if object_class:
            query["bool"]["must"].append({
                "nested": {
                    "path": "detections",
                    "query": {
                        "term": {"detections.class_name": object_class}
                    }
                }
            })

        results = await self.db.search(
            index="detection_logs",
            body={"query": query}
        )

        return {
            'total': results['hits']['total']['value'],
            'logs': [hit['_source'] for hit in results['hits']['hits']]
        }

    async def get_camera_status(self):
        """Get status of all active cameras"""
        cameras = await self.db.search(
            index="cameras",
            body={
                "query": {"match_all": {}}
            }
        )

        return {
            'cameras': [
                {
                    'camera_id': cam['_source']['camera_id'],
                    'name': cam['_source']['name'],
                    'status': cam['_source']['status'],
                    'last_frame': cam['_source']['last_frame_time'],
                    'fps': cam['_source']['current_fps']
                }
                for cam in cameras['hits']['hits']
            ]
        }
```

---

### 3. Data Layer

#### 3.1 OpenSearch Database

**Purpose:** Primary data store for all system data (logs, cameras, alerts, users).

**Index Structure:**

**Detection Logs Index:**
```json
{
  "mappings": {
    "properties": {
      "log_id": { "type": "keyword" },
      "camera_id": { "type": "keyword" },
      "timestamp": { "type": "date" },
      "frame_id": { "type": "keyword" },
      "detections": {
        "type": "nested",
        "properties": {
          "detection_id": { "type": "keyword" },
          "class_name": { "type": "keyword" },
          "class_id": { "type": "integer" },
          "confidence": { "type": "float" },
          "bbox": {
            "properties": {
              "x1": { "type": "float" },
              "y1": { "type": "float" },
              "x2": { "type": "float" },
              "y2": { "type": "float" }
            }
          }
        }
      },
      "detection_count": { "type": "integer" },
      "alerts": {
        "type": "nested",
        "properties": {
          "alert_id": { "type": "keyword" },
          "rule_id": { "type": "keyword" },
          "severity": { "type": "keyword" },
          "message": { "type": "text" }
        }
      }
    }
  }
}
```

**Cameras Index:**
```json
{
  "mappings": {
    "properties": {
      "camera_id": { "type": "keyword" },
      "name": { "type": "text" },
      "stream_url": { "type": "keyword" },
      "location": { "type": "text" },
      "status": { "type": "keyword" },
      "resolution": { "type": "keyword" },
      "fps": { "type": "integer" },
      "last_frame_time": { "type": "date" },
      "total_detections": { "type": "long" },
      "created_at": { "type": "date" },
      "updated_at": { "type": "date" }
    }
  }
}
```

**Alerts Index:**
```json
{
  "mappings": {
    "properties": {
      "alert_id": { "type": "keyword" },
      "camera_id": { "type": "keyword" },
      "rule_id": { "type": "keyword" },
      "severity": { "type": "keyword" },
      "message": { "type": "text" },
      "timestamp": { "type": "date" },
      "status": { "type": "keyword" },
      "acknowledged_by": { "type": "keyword" },
      "acknowledged_at": { "type": "date" },
      "related_log_ids": { "type": "keyword" }
    }
  }
}
```

**Database Client:**
```python
from opensearchpy import OpenSearch

class OpenSearchClient:
    def __init__(self, host='localhost', port=9200):
        self.client = OpenSearch(
            hosts=[{'host': host, 'port': port}],
            http_compress=True,
            use_ssl=False
        )
        self._create_indices()

    def _create_indices(self):
        """Create all required indices"""
        indices = {
            'detection_logs': DETECTION_LOGS_MAPPING,
            'cameras': CAMERAS_MAPPING,
            'alerts': ALERTS_MAPPING
        }

        for index_name, mapping in indices.items():
            if not self.client.indices.exists(index=index_name):
                self.client.indices.create(
                    index=index_name,
                    body=mapping
                )

    async def save_detection_log(self, log):
        """Save detection log to OpenSearch"""
        return self.client.index(
            index='detection_logs',
            id=log['log_id'],
            body=log
        )

    async def search_logs(self, query, from_=0, size=10):
        """Search detection logs"""
        return self.client.search(
            index='detection_logs',
            body={
                'query': query,
                'from': from_,
                'size': size,
                'sort': [{'timestamp': 'desc'}]
            }
        )
```

---

#### 3.2 Vector Database (ChromaDB/Qdrant)

**Purpose:** Store embeddings for semantic search in RAG pipeline.

**ChromaDB Setup:**
```python
import chromadb
from chromadb.config import Settings

class VectorDBClient:
    def __init__(self, persist_directory="./chroma_db"):
        self.client = chromadb.Client(Settings(
            persist_directory=persist_directory,
            anonymized_telemetry=False
        ))

        self.collection = self.client.get_or_create_collection(
            name="detection_logs",
            metadata={"hnsw:space": "cosine"}
        )

    def add_log_embedding(self, log_id, embedding, metadata):
        """Add log embedding to vector DB"""
        self.collection.add(
            ids=[log_id],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def semantic_search(self, query_embedding, n_results=5):
        """Perform semantic search"""
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results
```

**Alternative: Qdrant Setup:**
```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

class QdrantVectorDB:
    def __init__(self, host="localhost", port=6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "detection_logs"
        self._create_collection()

    def _create_collection(self):
        """Create Qdrant collection"""
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=384,  # MiniLM embedding size
                distance=Distance.COSINE
            )
        )

    def add_log_embedding(self, log_id, embedding, metadata):
        """Add log embedding"""
        point = PointStruct(
            id=log_id,
            vector=embedding,
            payload=metadata
        )
        self.client.upsert(
            collection_name=self.collection_name,
            points=[point]
        )

    def search(self, query_embedding, limit=5):
        """Search similar logs"""
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=limit
        )
        return results
```

---

### 4. Presentation Layer (Frontend)

#### 4.1 React Dashboard

**Main Components:**

**Dashboard Layout:**
```jsx
import React from 'react';
import CameraGrid from './components/CameraGrid';
import AlertPanel from './components/AlertPanel';
import ChatInterface from './components/ChatInterface';
import DetectionHistory from './components/DetectionHistory';

function Dashboard() {
  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>AI Surveillance System</h1>
        <div className="status-bar">
          <span>Active Cameras: <strong>3</strong></span>
          <span>Active Alerts: <strong>2</strong></span>
        </div>
      </header>

      <div className="dashboard-content">
        {/* Live camera feeds */}
        <section className="camera-section">
          <CameraGrid />
        </section>

        {/* Right sidebar */}
        <aside className="sidebar">
          <AlertPanel />
          <ChatInterface />
        </aside>
      </div>

      {/* Bottom section */}
      <section className="history-section">
        <DetectionHistory />
      </section>
    </div>
  );
}

export default Dashboard;
```

**CameraGrid Component:**
```jsx
import React, { useEffect, useRef } from 'react';
import { useWebSocket } from '../hooks/useWebSocket';

function CameraGrid() {
  const { detections, isConnected } = useWebSocket();
  const canvasRefs = useRef({});

  useEffect(() => {
    // Listen for frame updates
    detections.forEach(detection => {
      drawFrame(detection.camera_id, detection.frame, detection.detections);
    });
  }, [detections]);

  const drawFrame = (cameraId, frameData, detections) => {
    const canvas = canvasRefs.current[cameraId];
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    const img = new Image();

    img.onload = () => {
      // Draw frame
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);

      // Draw bounding boxes
      detections.forEach(det => {
        const [x1, y1, x2, y2] = det.bbox;
        const width = x2 - x1;
        const height = y2 - y1;

        // Box color based on class
        ctx.strokeStyle = getColorForClass(det.class_name);
        ctx.lineWidth = 3;
        ctx.strokeRect(x1, y1, width, height);

        // Label
        ctx.fillStyle = ctx.strokeStyle;
        ctx.font = '16px Arial';
        ctx.fillText(
          `${det.class_name} ${(det.confidence * 100).toFixed(1)}%`,
          x1,
          y1 - 5
        );
      });
    };

    img.src = `data:image/jpeg;base64,${frameData}`;
  };

  return (
    <div className="camera-grid">
      {cameras.map(camera => (
        <div key={camera.id} className="camera-card">
          <div className="camera-header">
            <h3>{camera.name}</h3>
            <span className={`status ${camera.status}`}>
              {camera.status}
            </span>
          </div>

          <canvas
            ref={el => canvasRefs.current[camera.id] = el}
            width={640}
            height={480}
            className="camera-canvas"
          />

          <div className="camera-stats">
            <span>FPS: {camera.fps}</span>
            <span>Objects: {camera.object_count}</span>
          </div>
        </div>
      ))}
    </div>
  );
}
```

**WebSocket Hook:**
```jsx
import { useEffect, useState } from 'react';
import { io } from 'socket.io-client';

export function useWebSocket(url = 'ws://localhost:8000') {
  const [socket, setSocket] = useState(null);
  const [detections, setDetections] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [isConnected, setIsConnected] = useState(false);

  useEffect(() => {
    const newSocket = io(url);

    newSocket.on('connect', () => {
      setIsConnected(true);
      console.log('WebSocket connected');
    });

    newSocket.on('disconnect', () => {
      setIsConnected(false);
      console.log('WebSocket disconnected');
    });

    newSocket.on('frame_with_detections', (data) => {
      setDetections(prev => [...prev, data].slice(-10));
    });

    newSocket.on('alert', (alert) => {
      setAlerts(prev => [alert, ...prev].slice(0, 20));

      // Browser notification
      if (Notification.permission === 'granted') {
        new Notification('Security Alert', {
          body: alert.message,
          icon: '/alert-icon.png'
        });
      }
    });

    setSocket(newSocket);

    return () => newSocket.close();
  }, [url]);

  return { socket, detections, alerts, isConnected };
}
```

---

## Data Flow Diagrams

### Overall System Data Flow

```
┌────────────────────────────────────────────────────────────────────┐
│                         DATA FLOW PIPELINE                         │
└────────────────────────────────────────────────────────────────────┘

PHASE 1: VIDEO INGESTION
━━━━━━━━━━━━━━━━━━━━━━━
📱 Phone Camera
      │
      │ (HTTP Stream)
      ▼
┌─────────────────┐
│ Video Receiver  │  ← Accepts MJPEG/WebRTC streams
└────────┬────────┘
         │
         │ (Raw Frames)
         ▼
┌─────────────────┐
│ Frame Extractor │  ← Extract at target FPS (10fps)
└────────┬────────┘
         │
         │ (Frame Buffer)
         ▼

PHASE 2: AI PROCESSING
━━━━━━━━━━━━━━━━━━━━━━
┌─────────────────┐
│  Preprocessor   │  ← Resize, normalize, color convert
└────────┬────────┘
         │
         │ (Preprocessed Frame: 640x640)
         ▼
┌─────────────────┐
│  YOLO Model     │  ← Run inference
│  (Ultralytics)  │     • Person detection
└────────┬────────┘     • Object detection
         │              • Pose estimation
         │
         │ (Detection Results)
         │ [{class, bbox, conf}, ...]
         ▼

PHASE 3: ALERT EVALUATION
━━━━━━━━━━━━━━━━━━━━━━━━
┌─────────────────┐
│  Alert Engine   │  ← Evaluate rules
└────────┬────────┘     • Zone intrusion
         │              • Object counting
         │              • Stationary objects
         │
         ├──(No Alert)──────────┐
         │                      │
         │(Alert Triggered)     │
         ▼                      │
┌─────────────────┐             │
│ Alert Dispatcher│             │
└────────┬────────┘             │
         │                      │
         │                      │
         ▼                      ▼

PHASE 4: DATA STORAGE
━━━━━━━━━━━━━━━━━━━━━
┌──────────────────────────────┐
│      OpenSearch Database     │
│                              │
│  ┌────────────────────────┐  │
│  │   Detection Logs       │  │ ← Store all detections
│  │   {                    │  │
│  │     log_id,            │  │
│  │     camera_id,         │  │
│  │     timestamp,         │  │
│  │     detections: [...], │  │
│  │     alerts: [...]      │  │
│  │   }                    │  │
│  └────────────────────────┘  │
│                              │
│  ┌────────────────────────┐  │
│  │      Alerts            │  │ ← Store alerts
│  └────────────────────────┘  │
└──────────────────────────────┘
         │
         │ (Detection Log Text)
         ▼
┌──────────────────────────────┐
│    Embedding Generator       │
│    (SentenceTransformer)     │
└──────────────┬───────────────┘
               │
               │ (768-dim vector)
               ▼
┌──────────────────────────────┐
│      Vector Database         │
│      (ChromaDB/Qdrant)       │
│                              │
│   Enables semantic search    │
│   for RAG pipeline           │
└──────────────────────────────┘

PHASE 5: REAL-TIME DELIVERY
━━━━━━━━━━━━━━━━━━━━━━━━━━
┌──────────────────────────────┐
│    WebSocket Manager         │
│                              │
│  emit('frame_with_detections')│
│  emit('alert')               │
└──────────────┬───────────────┘
               │
               │ (WebSocket)
               ▼
┌──────────────────────────────┐
│       Browser Client         │
│                              │
│  • Update camera feeds       │
│  • Show bounding boxes       │
│  • Display alerts            │
│  • Browser notifications     │
└──────────────────────────────┘

PHASE 6: LLM QUERY FLOW
━━━━━━━━━━━━━━━━━━━━━━
User Question: "Show me person detections in last hour"
      │
      ▼
┌──────────────────┐
│  Chat Interface  │
└────────┬─────────┘
         │
         │ (HTTP POST /api/v1/chat)
         ▼
┌──────────────────┐
│   MCP Server     │  ← Interprets intent
└────────┬─────────┘     Selects tool
         │
         │ call: query_detections(
         │   start_time=now-1h,
         │   object_class="person"
         │ )
         ▼
┌──────────────────┐
│  OpenSearch      │  ← Execute query
└────────┬─────────┘
         │
         │ (Query Results)
         ▼
┌──────────────────┐
│   RAG Engine     │  ← Build context
└────────┬─────────┘     Retrieve similar logs
         │                from vector DB
         │
         │ (Context + Question)
         ▼
┌──────────────────┐
│  Local LLM       │  ← Generate answer
│  (Ollama/vLLM)   │
└────────┬─────────┘
         │
         │ (Natural Language Answer)
         ▼
┌──────────────────┐
│  Chat Interface  │  → Display to user
└──────────────────┘
```

### Detection Processing Flow

```
SINGLE FRAME PROCESSING TIMELINE
═════════════════════════════════

t=0ms     ┌──────────────────┐
          │ Frame Received   │
          └────────┬─────────┘
                   │
t=5ms              ▼
          ┌──────────────────┐
          │ Preprocess       │
          │ • Resize 640x640 │
          │ • BGR→RGB        │
          │ • Normalize      │
          └────────┬─────────┘
                   │
t=10ms             ▼
          ┌──────────────────┐
          │ YOLO Inference   │
          │ ~50-100ms        │
          └────────┬─────────┘
                   │
t=110ms            ▼
          ┌──────────────────┐
          │ Parse Results    │
          │ • Extract boxes  │
          │ • Filter by conf │
          └────────┬─────────┘
                   │
t=115ms            ▼
          ┌──────────────────┐
          │ Evaluate Rules   │
          │ ~5-10ms          │
          └────────┬─────────┘
                   │
t=125ms            ├─────────────┐
                   │             │
            (Alert)▼             ▼(No Alert)
          ┌──────────────┐  ┌────────────┐
          │Create Alert  │  │            │
          └──────┬───────┘  │            │
                 │          │            │
t=130ms          ▼          ▼            │
          ┌─────────────────────┐        │
          │ Save to OpenSearch  │◄───────┘
          │ • Detection log     │
          │ • Alert (if any)    │
          └──────┬──────────────┘
                 │
t=135ms          ▼
          ┌─────────────────────┐
          │ Generate Embedding  │
          │ ~10-20ms            │
          └──────┬──────────────┘
                 │
t=155ms          ▼
          ┌─────────────────────┐
          │ Save to Vector DB   │
          └──────┬──────────────┘
                 │
t=160ms          ▼
          ┌─────────────────────┐
          │ Emit to WebSocket   │
          │ • frame + detections│
          │ • alert (if any)    │
          └──────┬──────────────┘
                 │
t=165ms          ▼
          ┌─────────────────────┐
          │ Browser Receives    │
          │ • Draw on canvas    │
          │ • Show notification │
          └─────────────────────┘

TOTAL LATENCY: ~165ms per frame
THROUGHPUT: ~6 FPS per camera
```

---

## Technology Stack

### Complete Technology Breakdown

```
┌─────────────────────────────────────────────────────────────┐
│                    TECHNOLOGY STACK                         │
└─────────────────────────────────────────────────────────────┘

FRONTEND
────────
Framework:        React 18
                  • Component-based UI
                  • Hooks for state management
                  • Fast rendering

Alternative:      HTML + CSS + Jinja2
                  • Server-side rendering
                  • Simpler deployment

UI Library:       Tailwind CSS / Material-UI
                  • Responsive design
                  • Pre-built components

Real-time:        Socket.IO Client
                  • WebSocket communication
                  • Auto-reconnection

State Management: Redux Toolkit / Zustand
                  • Centralized state
                  • Dev tools

Canvas Drawing:   HTML5 Canvas API
                  • Draw bounding boxes
                  • Overlay detections


BACKEND
───────
Framework:        FastAPI (Python 3.10+)
                  • Async/await support
                  • Auto API docs (Swagger)
                  • Type hints with Pydantic
                  • WebSocket support

Web Server:       Uvicorn
                  • ASGI server
                  • High performance

Real-time:        Socket.IO (python-socketio)
                  • Bidirectional communication
                  • Room support

Background Tasks: asyncio / threading
                  • Concurrent video processing
                  • Non-blocking I/O


AI/ML STACK
───────────
Computer Vision:  OpenCV (cv2)
                  • Video capture
                  • Image preprocessing
                  • Frame manipulation

Object Detection: Ultralytics YOLOv8/v9/v10
                  • yolov8n.pt (nano - fastest)
                  • yolov8s.pt (small)
                  • yolov8m.pt (medium)

Models:           • YOLOv8n - Person/Object detection
                  • YOLOv8-pose - Pose estimation
                  • YOLOv8-seg - Segmentation (optional)

Inference:        PyTorch
                  • Backend for YOLO
                  • CUDA support for GPU


LLM STACK
─────────
Local LLM:        Ollama (Recommended)
                  • llama3:8b
                  • mistral:7b
                  • phi3:medium

Alternative:      vLLM
                  • Higher throughput
                  • Better GPU utilization
                  • Production-grade

Fallback:         OpenAI API / Anthropic API
                  • If local models insufficient
                  • For demo purposes

Embeddings:       SentenceTransformers
                  • all-MiniLM-L6-v2 (fast)
                  • all-mpnet-base-v2 (accurate)


RAG STACK
─────────
Vector DB:        ChromaDB (Recommended)
                  • Simple setup
                  • Embedded mode
                  • Python native

Alternative:      Qdrant
                  • High performance
                  • Advanced filtering
                  • Production-ready

Embedding Model:  sentence-transformers
                  • 384-dim vectors (MiniLM)
                  • SBERT models


MCP STACK
─────────
Implementation:   Custom Python MCP Server
                  • FastAPI endpoints
                  • Tool definitions
                  • JSON schemas

Tools:            • query_detections
                  • get_camera_status
                  • get_alerts
                  • analyze_pattern

Protocol:         JSON-RPC 2.0
                  • Standardized communication
                  • LLM compatible


DATABASE
────────
Primary DB:       OpenSearch 2.x
                  • Full-text search
                  • JSON document store
                  • Analytics
                  • Time-series data

Indices:          • detection_logs
                  • cameras
                  • alerts
                  • users
                  • annotations

Vector Storage:   ChromaDB / Qdrant
                  • Embeddings only
                  • Semantic search


CAMERA INPUT
────────────
Demo Setup:       IP Webcam (Android)
                  • MJPEG stream
                  • http://<ip>:8080/video

Alternative:      Custom web app
                  • WebRTC
                  • getUserMedia API

Streaming:        • RTSP (production)
                  • HTTP (demo)
                  • WebRTC (low latency)


DEPLOYMENT
──────────
Containerization: Docker + Docker Compose
                  • Isolated services
                  • Easy deployment

Orchestration:    Docker Compose (dev/demo)
                  • Multi-container setup

Process Manager:  Systemd / PM2
                  • Auto-restart
                  • Logging

Reverse Proxy:    Nginx (optional)
                  • Load balancing
                  • SSL termination


MONITORING
──────────
Logging:          Python logging
                  • Structured logs
                  • Log rotation

Metrics:          Prometheus (optional)
                  • System metrics
                  • Custom metrics

Visualization:    Grafana (optional)
                  • Real-time dashboards


DEVELOPMENT
───────────
Version Control:  Git
Package Manager:  pip / conda
Linting:          pylint / flake8
Formatting:       black / autopep8
Testing:          pytest
API Testing:      httpx / pytest-asyncio
```

### Detailed Package Requirements

**backend/requirements.txt:**
```
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-socketio==5.11.0
python-multipart==0.0.6

# Computer Vision & AI
opencv-python==4.9.0.80
ultralytics==8.1.0
torch==2.1.2
torchvision==0.16.2

# LLM & Embeddings
ollama==0.1.6
sentence-transformers==2.3.1
transformers==4.37.0

# Vector Database
chromadb==0.4.22
# OR qdrant-client==1.7.0

# Primary Database
opensearch-py==2.4.0

# Utilities
numpy==1.26.3
pillow==10.2.0
pydantic==2.5.3
python-dotenv==1.0.0
aiofiles==23.2.1

# MCP
jsonschema==4.20.0
```

**frontend/package.json:**
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "socket.io-client": "^4.6.1",
    "axios": "^1.6.5",
    "zustand": "^4.5.0",
    "tailwindcss": "^3.4.1"
  }
}
```

---

## Implementation Details

### Project Directory Structure

```
Final-Year-Project/
│
├── backend/
│   ├── main.py                      # FastAPI application entry
│   ├── config.py                    # Configuration management
│   ├── requirements.txt             # Python dependencies
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── cameras.py           # Camera management endpoints
│   │       ├── detections.py        # Detection query endpoints
│   │       ├── alerts.py            # Alert endpoints
│   │       ├── chat.py              # LLM chat endpoints
│   │       └── annotations.py       # Annotation endpoints
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── video_processor.py       # Video ingestion & frame extraction
│   │   ├── detection_engine.py      # YOLO detection
│   │   ├── alert_engine.py          # Rule evaluation & alerts
│   │   ├── llm_service.py           # Local LLM client
│   │   ├── rag_engine.py            # RAG pipeline
│   │   ├── mcp_server.py            # Custom MCP server
│   │   └── embedding_service.py     # Embedding generation
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── opensearch_client.py     # OpenSearch operations
│   │   ├── vector_db.py             # ChromaDB/Qdrant client
│   │   └── schemas.py               # Database schemas
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── detection.py             # Detection data models
│   │   ├── alert.py                 # Alert data models
│   │   ├── camera.py                # Camera data models
│   │   └── chat.py                  # Chat data models
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py                # Logging configuration
│   │   ├── validators.py            # Input validation
│   │   └── helpers.py               # Helper functions
│   │
│   └── tests/
│       ├── test_detection.py
│       ├── test_alerts.py
│       └── test_api.py
│
├── frontend/
│   ├── public/
│   │   ├── index.html
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── App.jsx                  # Main app component
│   │   ├── index.js                 # Entry point
│   │   │
│   │   ├── components/
│   │   │   ├── Dashboard/
│   │   │   │   ├── Dashboard.jsx
│   │   │   │   ├── CameraGrid.jsx
│   │   │   │   ├── LiveFeed.jsx
│   │   │   │   ├── DetectionOverlay.jsx
│   │   │   │   └── AlertPanel.jsx
│   │   │   │
│   │   │   ├── Chat/
│   │   │   │   ├── ChatInterface.jsx
│   │   │   │   ├── MessageList.jsx
│   │   │   │   └── InputBox.jsx
│   │   │   │
│   │   │   ├── History/
│   │   │   │   ├── DetectionHistory.jsx
│   │   │   │   ├── SearchFilters.jsx
│   │   │   │   └── Timeline.jsx
│   │   │   │
│   │   │   └── Common/
│   │   │       ├── Header.jsx
│   │   │       ├── Sidebar.jsx
│   │   │       └── StatusIndicator.jsx
│   │   │
│   │   ├── services/
│   │   │   ├── websocket.service.js
│   │   │   ├── api.service.js
│   │   │   └── storage.service.js
│   │   │
│   │   ├── hooks/
│   │   │   ├── useWebSocket.js
│   │   │   ├── useDetections.js
│   │   │   └── useCamera.js
│   │   │
│   │   ├── store/
│   │   │   ├── index.js
│   │   │   ├── camerasSlice.js
│   │   │   ├── detectionsSlice.js
│   │   │   └── alertsSlice.js
│   │   │
│   │   └── styles/
│   │       ├── index.css
│   │       └── Dashboard.css
│   │
│   ├── package.json
│   └── tailwind.config.js
│
├── models/
│   ├── yolov8n.pt                   # Pretrained YOLO model
│   ├── yolov8-pose.pt               # Pose estimation model
│   └── custom_model.pt              # Custom trained model (future)
│
├── data/
│   ├── annotations/                 # Annotated training data
│   ├── frames/                      # Captured frames for training
│   └── exports/                     # Exported datasets
│
├── docker/
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
│
├── docs/
│   ├── PROJECT_DOCUMENTATION_BASIC.md
│   ├── PROJECT_DOCUMENTATION_ADVANCED.md
│   ├── API_DOCUMENTATION.md
│   └── DEPLOYMENT_GUIDE.md
│
├── scripts/
│   ├── setup.sh                     # Initial setup script
│   ├── start_backend.sh             # Start backend server
│   ├── start_ollama.sh              # Start Ollama LLM
│   └── test_cameras.py              # Test camera connections
│
├── .env.example                     # Environment variables template
├── .gitignore
├── README.md
└── LICENSE
```

---

## Setup and Installation

### Prerequisites

```bash
# System Requirements
- OS: Linux (Ubuntu 20.04+) / macOS / Windows 10+
- RAM: 16GB minimum (32GB recommended for local LLM)
- GPU: NVIDIA GPU with 8GB+ VRAM (optional but recommended)
- Storage: 50GB free space

# Software Requirements
- Python 3.10 or higher
- Node.js 18 or higher (for React frontend)
- Docker & Docker Compose (optional)
- Git
```

### Step-by-Step Setup

#### 1. Clone Repository

```bash
git clone <repository-url>
cd Final-Year-Project
```

#### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download YOLO model
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

#### 3. Database Setup

**OpenSearch:**
```bash
# Using Docker
docker run -d \
  --name opensearch \
  -p 9200:9200 \
  -p 9600:9600 \
  -e "discovery.type=single-node" \
  -e "OPENSEARCH_INITIAL_ADMIN_PASSWORD=YourStrongPassword123!" \
  opensearchproject/opensearch:2.11.0

# Verify
curl http://localhost:9200
```

**ChromaDB:**
```bash
# ChromaDB will be created automatically on first run
# Or use Docker:
docker run -d \
  --name chromadb \
  -p 8000:8000 \
  chromadb/chroma:latest
```

#### 4. Local LLM Setup (Ollama)

```bash
# Install Ollama
# Linux:
curl -fsSL https://ollama.com/install.sh | sh

# Mac:
brew install ollama

# Windows: Download from ollama.com

# Start Ollama
ollama serve

# Pull model (in new terminal)
ollama pull llama3:8b
# Or smaller model:
ollama pull phi3:medium
```

#### 5. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Create .env file
echo "REACT_APP_API_URL=http://localhost:8000" > .env
echo "REACT_APP_WS_URL=ws://localhost:8000" >> .env
```

#### 6. Configuration

Create `backend/.env`:
```env
# API Settings
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True

# OpenSearch
OPENSEARCH_HOST=localhost
OPENSEARCH_PORT=9200
OPENSEARCH_USER=admin
OPENSEARCH_PASSWORD=YourStrongPassword123!

# ChromaDB
CHROMADB_HOST=localhost
CHROMADB_PORT=8000

# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3:8b

# Video Processing
TARGET_FPS=10
MAX_CAMERAS=10
FRAME_BUFFER_SIZE=30

# Alert Settings
ALERT_COOLDOWN=30
MAX_ALERTS_PER_MINUTE=10
```

#### 7. Initialize Database

```bash
cd backend
python scripts/init_database.py
```

#### 8. Start Services

**Terminal 1 - Ollama:**
```bash
ollama serve
```

**Terminal 2 - Backend:**
```bash
cd backend
source venv/bin/activate
python main.py
```

**Terminal 3 - Frontend:**
```bash
cd frontend
npm start
```

#### 9. Setup Phone Cameras

**Option A: IP Webcam App**
```
1. Install "IP Webcam" from Play Store (Android)
2. Open app → Scroll down → "Start server"
3. Note the IP address shown (e.g., http://192.168.1.100:8080)
4. In browser, go to http://localhost:3000
5. Add camera with URL: http://192.168.1.100:8080/video
```

**Option B: Browser-based**
```
1. Open phone browser
2. Go to http://<your-pc-ip>:3000/camera
3. Allow camera access
4. Camera will stream automatically
```

---

## Deployment Guide

### Docker Deployment

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: ../docker/Dockerfile.backend
    ports:
      - "8000:8000"
    environment:
      - OPENSEARCH_HOST=opensearch
      - CHROMADB_HOST=chromadb
      - OLLAMA_BASE_URL=http://ollama:11434
    volumes:
      - ./models:/app/models
      - ./data:/app/data
    depends_on:
      - opensearch
      - chromadb
      - ollama
    networks:
      - app-network

  frontend:
    build:
      context: ./frontend
      dockerfile: ../docker/Dockerfile.frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://localhost:8000
    depends_on:
      - backend
    networks:
      - app-network

  opensearch:
    image: opensearchproject/opensearch:2.11.0
    ports:
      - "9200:9200"
    environment:
      - discovery.type=single-node
      - OPENSEARCH_INITIAL_ADMIN_PASSWORD=YourStrongPassword123!
    volumes:
      - opensearch-data:/usr/share/opensearch/data
    networks:
      - app-network

  chromadb:
    image: chromadb/chroma:latest
    ports:
      - "8000:8000"
    volumes:
      - chroma-data:/chroma/chroma
    networks:
      - app-network

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama-data:/root/.ollama
    networks:
      - app-network

volumes:
  opensearch-data:
  chroma-data:
  ollama-data:

networks:
  app-network:
    driver: bridge
```

**Start with Docker:**
```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

## API Specifications

### REST API Endpoints

**Camera Management:**
```
POST   /api/v1/cameras              # Add new camera
GET    /api/v1/cameras              # List all cameras
GET    /api/v1/cameras/{id}         # Get camera details
PUT    /api/v1/cameras/{id}         # Update camera
DELETE /api/v1/cameras/{id}         # Remove camera
POST   /api/v1/cameras/{id}/start   # Start camera stream
POST   /api/v1/cameras/{id}/stop    # Stop camera stream
```

**Detections:**
```
GET    /api/v1/detections           # Query detections
GET    /api/v1/detections/{id}      # Get specific detection
GET    /api/v1/detections/stats     # Get detection statistics
```

**Alerts:**
```
GET    /api/v1/alerts               # List alerts
GET    /api/v1/alerts/{id}          # Get alert details
PUT    /api/v1/alerts/{id}/ack      # Acknowledge alert
DELETE /api/v1/alerts/{id}          # Delete alert
```

**Chat/LLM:**
```
POST   /api/v1/chat                 # Send chat message
GET    /api/v1/chat/history         # Get chat history
```

### WebSocket Events

**Client → Server:**
```
connect                             # Connect to WebSocket
subscribe_camera {camera_id}        # Subscribe to camera feed
unsubscribe_camera {camera_id}      # Unsubscribe
```

**Server → Client:**
```
frame_with_detections {             # Real-time detection result
  camera_id,
  frame,
  detections
}

alert {                             # Real-time alert
  alert_id,
  camera_id,
  severity,
  message
}

camera_status {                     # Camera status update
  camera_id,
  status,
  fps
}
```

---

## Performance Considerations

### Expected Performance Metrics

```
Single Camera Processing:
- Frame Rate: 10 FPS target
- Detection Latency: ~100-150ms per frame
- End-to-end Latency: ~200ms (camera → browser)

Multiple Cameras (3 cameras):
- Combined throughput: 30 FPS
- Per-camera: 10 FPS maintained

Resource Usage (per camera):
- CPU: ~25% (1 core @ 3GHz)
- GPU: ~2GB VRAM (if available)
- RAM: ~500MB
- Network: ~2-5 Mbps

Database Operations:
- Write: ~100 logs/second
- Read: ~1000 queries/second
- Search: <100ms for recent data

LLM Response Time:
- Ollama (llama3:8b): 2-5 seconds
- vLLM: 1-3 seconds
- API fallback: 1-2 seconds
```

### Optimization Tips

1. **Use GPU acceleration** for YOLO inference
2. **Adjust frame rate** based on use case (lower = less load)
3. **Implement frame skipping** during high load
4. **Use smaller YOLO model** (yolov8n) for real-time
5. **Cache LLM responses** for common queries
6. **Batch database writes** (every 10 frames)
7. **Compress video streams** before sending to browser

---

## Testing

### Unit Tests

```bash
cd backend
pytest tests/
```

### Integration Tests

```bash
# Test camera connection
python scripts/test_cameras.py

# Test detection pipeline
python scripts/test_detection.py

# Test LLM integration
python scripts/test_llm.py
```

### Load Testing

```bash
# Simulate multiple cameras
python scripts/load_test.py --cameras 5 --duration 60
```

---

## Troubleshooting

### Common Issues

**1. YOLO model not loading:**
```bash
# Re-download model
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt', verbose=True)"
```

**2. OpenSearch connection failed:**
```bash
# Check if running
curl http://localhost:9200

# Restart
docker restart opensearch
```

**3. Ollama not responding:**
```bash
# Check status
ollama list

# Restart service
systemctl restart ollama  # Linux
brew services restart ollama  # Mac
```

**4. Phone camera not connecting:**
```bash
# Ensure same network
# Check firewall
# Verify URL: http://<phone-ip>:8080/video
```

**5. High CPU usage:**
```bash
# Reduce FPS in config.py
TARGET_FPS = 5  # Lower from 10

# Use smaller model
YOLO_MODEL = 'yolov8n.pt'  # Nano model
```

---

## Future Enhancements

1. **Multi-model ensemble** (YOLOv8 + custom models)
2. **Real-time pose tracking** (activity recognition)
3. **Face recognition** (with privacy controls)
4. **License plate recognition** (for parking/traffic)
5. **Crowd density heatmaps**
6. **Anomaly detection** (unusual behavior)
7. **Cloud deployment** (AWS/GCP/Azure)
8. **Mobile app** (native iOS/Android)
9. **Edge deployment** (NVIDIA Jetson)
10. **Advanced RAG** (multi-modal embeddings)

---

## License

[Specify your license here]

---

## Contributors

- **Your Name** - Lead Developer
- **Mentor Name** - Project Supervisor

---

## Appendix

### Glossary

- **YOLO**: You Only Look Once - Real-time object detection algorithm
- **RAG**: Retrieval-Augmented Generation - LLM technique with external knowledge
- **MCP**: Model Context Protocol - Standard for LLM tool integration
- **OpenSearch**: Open-source search and analytics engine
- **Ollama**: Tool for running local LLMs
- **vLLM**: High-performance LLM inference engine
- **ChromaDB**: Embedding database for vector search

### References

- [Ultralytics YOLO Documentation](https://docs.ultralytics.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://ollama.com/docs)
- [OpenSearch Documentation](https://opensearch.org/docs/)
- [ChromaDB Documentation](https://docs.trychroma.com/)

---

**End of Basic Implementation Documentation**
