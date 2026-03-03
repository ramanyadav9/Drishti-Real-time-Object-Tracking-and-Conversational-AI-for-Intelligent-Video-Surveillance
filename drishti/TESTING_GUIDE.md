# Drishti - Testing & Status Guide

## Current Build Status

| Phase | Status | Description |
|-------|--------|-------------|
| Phase 0 | DONE | Project scaffolding, directory rename, file cleanup |
| Phase 1 | DONE | Core AI Pipeline + Backend API (30 files) |
| Phase 3 | DONE | React Frontend Dashboard (63 files) |
| Phase 2 | NOT STARTED | Intelligence Service (RAG + Chat) |
| Phase 4 | NOT STARTED | Docker, Testing Suite, Documentation |

---

## How to Test Right Now

### Mode 1: Frontend Only (Mock Data - No Backend Needed)

**Requirements:** Node.js installed

**Steps:**
```bash
cd drishti/frontend
npm install
npm run dev
```

**Login Credentials:**
- Username: `admin`
- Password: `admin`

**What You'll See:**
- Login page with dark theme
- Dashboard with mock stats (1247 total events, 23 alerts, 2 active cameras, 42 unique faces)
- 3 mock cameras (Main Entrance, Parking Lot, Server Room)
- Fake event feed with detection, zone entry, restricted breach, loitering alerts
- Analytics page with bar/line charts showing mock hourly data
- Faces gallery with 5 mock face entries
- 3 mock zones (Restricted Server Area, Lobby Waiting Zone, Emergency Exit)
- Chat page (shows "Intelligence service not yet available - Phase 2")
- Settings page with health check status (shows "Backend Unreachable" in mock mode)

**How to Confirm Mock Mode:**
- Open browser DevTools (F12) → Console tab
- You'll see: `[Drishti] Mock mode active - backend unreachable`

**Expected Output:**
- All pages render without errors
- Navigation between pages works (Dashboard, Cameras, Events, Zones, Faces, Analytics, Chat, Settings)
- Mock data populates all tables, cards, and charts
- Dark theme UI with Drishti branding

---

### Mode 2: Full Stack (Backend + Frontend)

**Requirements:**
- Python 3.12 with virtual environment
- PostgreSQL running with `drishti_db` database created
- Node.js installed

**Step 1: Install Backend Dependencies**
```bash
cd drishti/services/backend
uv venv --python 3.12
uv pip install -r requirements.txt
```

**Step 2: Start Backend**
```bash
cd drishti/services/backend
source .venv/Scripts/activate    # Windows: .venv\Scripts\activate
uvicorn app.main:app --port 8000
```

**Expected Backend Output:**
```
INFO:     Started server process
INFO:     Waiting for application startup
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000
```

On first startup, the backend will:
- Connect to PostgreSQL (`drishti_db`)
- Auto-create all tables (cameras, zones, events, faces, users)
- Create default admin user (username: `admin`, password: `admin`)

**Step 3: Start Frontend**
```bash
cd drishti/frontend
npm run dev
```

**Step 4: Open Browser**
- Go to `http://localhost:3000`
- Login with `admin` / `admin`
- Frontend auto-detects backend and switches to real API calls

---

### Mode 2: Testing the API Endpoints

After backend is running, test these endpoints:

**Get JWT Token:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -d "username=admin&password=admin"
```
Expected: `{"access_token": "eyJ...", "token_type": "bearer"}`

**Health Check:**
```bash
curl http://localhost:8000/api/v1/health
```
Expected: `{"status": "ok", "service": "drishti-backend", "active_cameras": 0}`

**Add a Camera (webcam):**
```bash
curl -X POST http://localhost:8000/api/v1/cameras \
  -H "Authorization: Bearer <YOUR_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name":"My Webcam","rtsp_url":"0"}'
```
Expected: `{"id": 1, "name": "My Webcam", "status": "stopped"}`

**Start AI Processing:**
```bash
curl -X POST http://localhost:8000/api/v1/cameras/1/start \
  -H "Authorization: Bearer <YOUR_TOKEN>"
```
Expected: `{"success": true, "camera_id": 1, "status": "running"}`

**View Live Stream (browser):**
```
http://localhost:8000/api/v1/streams/1/mjpeg?token=<YOUR_TOKEN>
```
Expected: Live video feed with bounding boxes, face IDs, and zone overlays

**Check Events Being Generated:**
```bash
curl http://localhost:8000/api/v1/events?limit=10 \
  -H "Authorization: Bearer <YOUR_TOKEN>"
```
Expected: JSON array of detection events with timestamps, face IDs, posture info

**Create a Zone:**
```bash
curl -X POST http://localhost:8000/api/v1/zones \
  -H "Authorization: Bearer <YOUR_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Zone","zone_type":"restricted","points":[[0.2,0.2],[0.8,0.2],[0.8,0.8],[0.2,0.8]],"camera_id":1}'
```
Expected: `{"id": 1, "name": "Test Zone", "zone_type": "restricted"}`

**List Faces (auto-enrolled):**
```bash
curl http://localhost:8000/api/v1/faces \
  -H "Authorization: Bearer <YOUR_TOKEN>"
```
Expected: JSON array of detected faces with face_id, name, first_seen, last_seen

**SSE Real-time Events (browser):**
```
http://localhost:8000/api/v1/events/stream?token=<YOUR_TOKEN>
```
Expected: Server-sent events streaming in real-time as detections happen

**Analytics Summary:**
```bash
curl http://localhost:8000/api/v1/analytics/summary \
  -H "Authorization: Bearer <YOUR_TOKEN>"
```
Expected: `{"total_events": N, "today_events": N, "alerts": N, "unique_faces": N, "active_cameras": N}`

---

## What Each AI Pipeline Step Produces

When a camera is running, the AI pipeline generates these events:

| Event | When | Severity |
|-------|------|----------|
| `detection` | Person appears in frame | 2 (Low) |
| `state_change` | Face identified or posture changes (Standing/Sitting/Lying) | 3 (Medium) |
| `zone_entry` | Person enters a defined zone | 4 (Medium) |
| `zone_exit` | Person leaves a defined zone | 3 (Medium) |
| `loitering_alert` | Person stays in loitering zone beyond threshold | 5 (High) |
| `restricted_breach` | Person enters restricted zone | 9 (Critical) |

**Pipeline Flow:**
```
Camera Frame
  → YOLOv8 (person detection)
    → ByteTrack (multi-object tracking)
      → InsightFace + FAISS (face recognition & enrollment)
      → MediaPipe (pose: Standing/Sitting/Lying)
        → Zone Checker (polygon intersection)
          → Event Generator → PostgreSQL + SSE broadcast
```

---

## Project File Structure

```
drishti/
├── services/backend/                 # Phase 1 - DONE
│   ├── app/
│   │   ├── main.py                   # FastAPI entry + auth endpoint
│   │   ├── config.py                 # Pydantic settings
│   │   ├── core/
│   │   │   ├── database.py           # Async SQLAlchemy + PostgreSQL
│   │   │   └── security.py           # JWT auth, RBAC, User model
│   │   ├── models/
│   │   │   ├── camera.py, zone.py, event.py, face.py, track.py
│   │   │   └── __init__.py
│   │   ├── ai/
│   │   │   ├── detector.py           # YOLOv8 wrapper
│   │   │   ├── tracker.py            # ByteTrack wrapper
│   │   │   ├── face_recognition.py   # InsightFace + FAISS
│   │   │   ├── pose_detector.py      # MediaPipe
│   │   │   ├── zone_checker.py       # Polygon intersection
│   │   │   └── drishti_processor.py  # Main orchestrator (350+ lines)
│   │   ├── services/
│   │   │   ├── camera_manager.py     # Start/stop camera processors
│   │   │   ├── track_state.py        # Per-track state management
│   │   │   ├── event_processor.py    # PostgreSQL persistence + SSE
│   │   │   ├── event_aggregator.py   # Analytics queries
│   │   │   └── storage_service.py    # Filesystem storage
│   │   └── api/v1/
│   │       ├── health.py, cameras.py, events.py
│   │       ├── zones.py, faces.py, streams.py, analytics.py
│   │       ├── chat.py               # Empty (Phase 2)
│   │       └── reports.py            # Empty (Phase 2)
│   ├── ai_models/
│   │   ├── yolov8n.pt               # Person detection model (6.3 MB)
│   │   └── yolov8n-pose.pt          # Pose detection model (6.6 MB)
│   ├── data/faces_clean/
│   │   ├── index.faiss              # Face embedding index (158 MB)
│   │   └── meta.pkl                 # Face ID mapping (962 KB)
│   ├── requirements.txt
│   └── .env
│
├── frontend/                         # Phase 3 - DONE
│   ├── src/
│   │   ├── main.jsx, App.jsx, index.css
│   │   ├── components/common/        # Sidebar, Header, Alert, Button, Loading, Modal
│   │   ├── hooks/                    # useSSE, useCamera, useEvents, useZones, useChat
│   │   ├── services/                 # api.js (with mock fallback), cameraApi, eventApi, etc.
│   │   └── pages/
│   │       ├── Dashboard/            # Stats + camera preview + live events
│   │       ├── Cameras/              # Grid + MJPEG stream + add/start/stop
│   │       ├── Events/               # Filters + list + detail + timeline
│   │       ├── Zones/                # List + create/edit zones
│   │       ├── Faces/                # Gallery + name assignment
│   │       ├── Analytics/            # Charts + summary stats
│   │       ├── Chat/                 # Chat UI (Phase 2 placeholder)
│   │       ├── Settings/             # Health check + config display
│   │       └── Login.jsx             # Auth page
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── services/intelligence-service/    # Phase 2 - NOT STARTED
│   └── (empty placeholder files)
│
└── TESTING_GUIDE.md                  # This file
```

---

## Phases Remaining

### Phase 2: Intelligence Service (RAG + Chat)

**What it is:** A separate microservice that lets users ask natural language questions about surveillance events.

**Location:** `drishti/services/intelligence-service/`

**Components to build:**
| Component | Purpose |
|-----------|---------|
| ChromaDB vector store | Store event embeddings for semantic search |
| Ollama / Groq LLM | Generate natural language answers |
| RAG pipeline | Query → retrieve relevant events → generate answer |
| Event embedding pipeline | Read events from PostgreSQL → embed into ChromaDB |
| Chat API endpoints | `/chat`, `/rag/query`, `/reports` |
| MCP server | Tool-based LLM interaction |

**Example queries it will answer:**
- "How many people entered Building A today?"
- "Show me all security breaches this week"
- "Who was loitering near the server room?"
- "Generate a daily security summary report"

**Backend files to connect:**
- `app/api/v1/chat.py` (currently empty)
- `app/api/v1/reports.py` (currently empty)
- `app/services/intelligence_client.py` (currently empty)

**Requirements:**
- Ollama running locally (free, local LLM) OR Groq API key (free tier, cloud)
- ChromaDB (Python package, no separate server needed)

---

### Phase 4: Integration & Polish

**What it covers:**

| Task | Description |
|------|-------------|
| Docker Compose | Single `docker-compose up` to start all services |
| Alembic migrations | Proper database version control instead of auto-create |
| Testing suite | Unit tests for AI modules, API integration tests |
| CI/CD | GitHub Actions for automated testing |
| Documentation | API docs, deployment guide, user manual |
| Performance | GPU optimization, connection pooling, caching with Redis |
| Security hardening | Rate limiting, input validation, CORS lockdown |

---

## Known Limitations (Current Build)

1. **No dependency installation yet** - Backend Python packages not installed (needs Python 3.12 + uv)
2. **Face images not copied** - FAISS index exists but face thumbnail images from app-V10 not copied
3. **InsightFace model** - `buffalo_l` model auto-downloads on first run (~300MB, needs internet)
4. **Chat is placeholder** - Returns "Phase 2" message until Intelligence Service is built
5. **Zone drawer** - Frontend zone editor is a form-based input, not a visual polygon drawer on the camera feed
6. **No tests** - No unit or integration tests yet (Phase 4)
7. **No Docker** - Must run services manually (Phase 4)
