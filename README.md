# Drishti (दृष्टि) - AI-Powered Intelligent Surveillance System

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat&logo=react)](https://reactjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Drishti** is a real-time AI surveillance system that detects people, recognizes faces, tracks movement, monitors zones, and generates security events - all powered by YOLOv8, InsightFace, and MediaPipe.

---

## What It Does

- **Detects people** in real-time using YOLOv8 object detection
- **Tracks individuals** across frames using ByteTrack multi-object tracking
- **Recognizes faces** automatically using InsightFace + FAISS vector search
- **Estimates posture** (Standing/Sitting/Lying) using MediaPipe
- **Monitors zones** - restricted area breaches and loitering detection
- **Generates events** stored in PostgreSQL with real-time SSE streaming
- **Dashboard** - React frontend with live camera feeds, event timeline, analytics

---

## Architecture

```
Camera Feed
  |
  v
+------------------+     +------------------+     +------------------+
|   YOLOv8         | --> |   ByteTrack      | --> |   InsightFace    |
|   Person Detect  |     |   Multi-Track    |     |   Face + FAISS   |
+------------------+     +------------------+     +------------------+
                                                          |
                                                          v
+------------------+     +------------------+     +------------------+
|   Zone Checker   | <-- |   MediaPipe      | <-- |   Track State    |
|   Polygon Test   |     |   Pose Detect    |     |   Manager        |
+------------------+     +------------------+     +------------------+
         |
         v
+------------------+     +------------------+
|   Event          | --> |   PostgreSQL     |
|   Processor      |     |   + SSE Stream   |
+------------------+     +------------------+
         |
         v
+------------------+
|   React Frontend |
|   Dashboard      |
+------------------+
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend API** | FastAPI (Python 3.12) |
| **Database** | PostgreSQL + asyncpg + SQLAlchemy |
| **Object Detection** | YOLOv8n (Ultralytics) |
| **Tracking** | ByteTrack (via Supervision) |
| **Face Recognition** | InsightFace (buffalo_l) + FAISS |
| **Pose Estimation** | MediaPipe |
| **Auth** | JWT + bcrypt + RBAC |
| **Frontend** | React 18 + Vite + Tailwind CSS |
| **Charts** | Recharts |
| **Real-time** | Server-Sent Events (SSE) |
| **Video Stream** | MJPEG over HTTP |

---

## Project Structure

```
drishti/
├── services/backend/              # FastAPI Backend
│   ├── app/
│   │   ├── main.py                # App entry + auth endpoint
│   │   ├── config.py              # Pydantic settings
│   │   ├── core/
│   │   │   ├── database.py        # Async SQLAlchemy + PostgreSQL
│   │   │   └── security.py        # JWT, RBAC, User model
│   │   ├── models/
│   │   │   ├── camera.py          # Camera table
│   │   │   ├── zone.py            # Zone table (restricted/loitering)
│   │   │   ├── event.py           # Event table
│   │   │   ├── face.py            # Face table
│   │   │   └── track.py           # In-memory track state (Pydantic)
│   │   ├── ai/
│   │   │   ├── detector.py        # YOLOv8 wrapper
│   │   │   ├── tracker.py         # ByteTrack wrapper
│   │   │   ├── face_recognition.py # InsightFace + FAISS
│   │   │   ├── pose_detector.py   # MediaPipe pose
│   │   │   ├── zone_checker.py    # Polygon intersection
│   │   │   └── drishti_processor.py # Main AI orchestrator
│   │   ├── services/
│   │   │   ├── camera_manager.py  # Start/stop camera processors
│   │   │   ├── track_state.py     # Per-track state management
│   │   │   ├── event_processor.py # DB persistence + SSE broadcast
│   │   │   ├── event_aggregator.py # Analytics queries
│   │   │   └── storage_service.py # Filesystem storage
│   │   └── api/v1/
│   │       ├── health.py          # Health check
│   │       ├── cameras.py         # Camera CRUD + start/stop
│   │       ├── events.py          # Event list + SSE stream
│   │       ├── zones.py           # Zone CRUD
│   │       ├── faces.py           # Face management
│   │       ├── streams.py         # MJPEG video streaming
│   │       └── analytics.py      # Stats & charts data
│   ├── ai_models/                 # YOLOv8 model weights
│   ├── requirements.txt
│   └── .env
│
├── frontend/                      # React Dashboard
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard/         # Stats + camera preview + live events
│   │   │   ├── Cameras/           # Camera grid with MJPEG streams
│   │   │   ├── Events/            # Event list + filters + timeline
│   │   │   ├── Zones/             # Zone management
│   │   │   ├── Faces/             # Face gallery + name assignment
│   │   │   ├── Analytics/         # Charts + summary stats
│   │   │   ├── Chat/              # AI chat (Phase 2)
│   │   │   └── Settings/          # Config + health check
│   │   ├── services/              # API client with mock fallback
│   │   ├── hooks/                 # useSSE, useCamera, useEvents, etc.
│   │   └── components/common/     # Sidebar, Header, Modal, etc.
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── TESTING_GUIDE.md               # Testing instructions
└── README.md                      # This file
```

---

## Quick Start

### Prerequisites

- Python 3.12
- PostgreSQL (with database `drishti_db` created)
- Node.js 18+
- [uv](https://github.com/astral-sh/uv) (Python package manager)

### Backend Setup

```bash
cd drishti/services/backend

# Create venv and install dependencies
uv venv --python 3.12
uv pip install -r requirements.txt

# Start the backend (auto-creates tables + default admin user)
uvicorn app.main:app --port 8000
```

### Frontend Setup

```bash
cd drishti/frontend

npm install
npm run dev
```

Open `http://localhost:3000` and login with `admin` / `admin`.

### Frontend-Only Mode (No Backend)

The frontend has a built-in **mock mode** that activates when the backend is unreachable. Just run:

```bash
cd drishti/frontend
npm install
npm run dev
```

You'll see the full dashboard populated with mock data (fake cameras, events, faces, analytics).

---

## API Endpoints

All endpoints require JWT authentication (except login and health).

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/login` | Get JWT token |

### Cameras
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/cameras` | List all cameras |
| POST | `/api/v1/cameras` | Add a camera |
| GET | `/api/v1/cameras/:id` | Get camera details |
| PUT | `/api/v1/cameras/:id` | Update camera |
| DELETE | `/api/v1/cameras/:id` | Delete camera |
| POST | `/api/v1/cameras/:id/start` | Start AI processing |
| POST | `/api/v1/cameras/:id/stop` | Stop AI processing |

### Events
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/events` | List events (filterable) |
| GET | `/api/v1/events/alerts` | Recent alerts only |
| GET | `/api/v1/events/stream` | SSE real-time event stream |

### Zones
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/zones` | List zones |
| POST | `/api/v1/zones` | Create zone |
| PUT | `/api/v1/zones/:id` | Update zone |
| DELETE | `/api/v1/zones/:id` | Delete zone |

### Faces
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/faces` | List detected faces |
| PUT | `/api/v1/faces/:id` | Assign name to face |
| GET | `/api/v1/faces/:id/image` | Get face thumbnail |

### Streams
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/streams/:id/mjpeg` | Live MJPEG video stream |
| GET | `/api/v1/streams/:id/snapshot` | Single JPEG snapshot |

### Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/analytics/summary` | Overall stats |
| GET | `/api/v1/analytics/hourly` | Hourly event breakdown |
| GET | `/api/v1/analytics/cameras` | Per-camera stats |

---

## Event Types

| Event | Trigger | Severity |
|-------|---------|----------|
| `detection` | Person appears in frame | 2 |
| `state_change` | Face identified or posture changes | 3 |
| `zone_entry` | Person enters a defined zone | 4 |
| `zone_exit` | Person leaves a defined zone | 3 |
| `loitering_alert` | Person stays too long in loitering zone | 5 |
| `restricted_breach` | Person enters restricted zone | 9 |

---

## Database Schema

**PostgreSQL tables (auto-created on startup):**

- `users` - id, username, password_hash, role (super_admin/admin/moderator)
- `cameras` - id, name, rtsp_url, location, building, block, status
- `zones` - id, name, zone_type (restricted/loitering), points (JSON polygon), threshold, camera_id
- `events` - id, event_type, timestamp, camera_id, zone_id, face_id, person_name, posture, severity, description
- `faces` - id, face_id (F0001...), name, image_path, embedding_index, first_seen, last_seen, is_registered

---

## Development Status

### Done

- [x] **Phase 0** - Project scaffolding, directory structure, file cleanup
- [x] **Phase 1** - Core AI pipeline + backend API (30 files)
  - [x] YOLOv8 person detection
  - [x] ByteTrack multi-object tracking
  - [x] InsightFace + FAISS face recognition
  - [x] MediaPipe pose estimation
  - [x] Zone checking (restricted + loitering)
  - [x] Event persistence to PostgreSQL
  - [x] SSE real-time event streaming
  - [x] JWT authentication + RBAC
  - [x] MJPEG video streaming
  - [x] Analytics queries
- [x] **Phase 3** - React frontend dashboard (63 files)
  - [x] Login page with JWT auth
  - [x] Dashboard with live stats + camera previews
  - [x] Camera management (add/start/stop/stream)
  - [x] Event list with filters + timeline view
  - [x] Zone management
  - [x] Face gallery with name assignment
  - [x] Analytics with Recharts charts
  - [x] Settings + health check
  - [x] Mock data mode (works without backend)

### Remaining

- [ ] **Phase 2** - Intelligence Service (RAG + LLM chat)
  - [ ] ChromaDB vector store for event embeddings
  - [ ] Ollama/Groq LLM integration
  - [ ] RAG pipeline (query -> retrieve -> generate)
  - [ ] Natural language chat API
  - [ ] MCP server for tool-based LLM interaction
- [ ] **Phase 4** - Integration & Polish
  - [ ] Docker Compose
  - [ ] Alembic database migrations
  - [ ] Unit + integration tests
  - [ ] Performance optimization
  - [ ] Production deployment guide

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Windows 10+ / Linux / macOS | Windows 11 / Ubuntu 22.04 |
| Python | 3.12 | 3.12 |
| RAM | 8 GB | 16 GB |
| GPU | None (CPU mode) | NVIDIA GPU with CUDA |
| Storage | 10 GB | 30 GB |
| Database | PostgreSQL 14+ | PostgreSQL 16 |

---

## Author

**Raman** - Final Year Project (2025-2026)

Computer Science & Engineering

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

- [Ultralytics](https://github.com/ultralytics/ultralytics) - YOLOv8 object detection
- [InsightFace](https://github.com/deepinsight/insightface) - Face recognition
- [FAISS](https://github.com/facebookresearch/faiss) - Vector similarity search
- [MediaPipe](https://github.com/google/mediapipe) - Pose estimation
- [Supervision](https://github.com/roboflow/supervision) - ByteTrack tracking
- [FastAPI](https://fastapi.tiangolo.com/) - Backend framework
- [React](https://reactjs.org/) - Frontend framework
