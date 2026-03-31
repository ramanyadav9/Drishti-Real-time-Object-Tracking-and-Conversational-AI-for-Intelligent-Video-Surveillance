# Drishti: A RAG-Augmented Conversational AI Framework for Real-Time Intelligent Video Surveillance

**Raman Yadav, Manshinder Singh, Kartik Karmore, Raj Loniya, Ruturaj Tayade**

Department of Computer Science and Engineering, G H Raisoni College of Engineering & Management Nagpur
(An Autonomous Institute Affiliated to Rashtrasant Tukadoji Maharaj Nagpur University, Nagpur)

**Guide: Prof. Hemlata Kosare**, Assistant Professor, Department of CSE

---

## Abstract

Video surveillance today still depends on humans staring at screens. After about 20 minutes, operator attention drops by over 45%, and critical events get missed. Deep learning models like YOLOv8, ByteTrack, and InsightFace have automated detection, tracking, and face recognition — but the output is still bounding boxes and alert logs. An operator cannot ask the system "who entered the server room at night?" and get an answer back.

We built Drishti, a system that adds a conversational layer on top of real-time surveillance. It works by converting detection events into text, embedding them into ChromaDB (a vector database), and answering user queries through a hybrid pipeline: 5 MCP-based SQL tools retrieve precise data from PostgreSQL, while vector search adds semantic context. We cap the total context fed to the LLM at 4000 characters across all tools — this keeps responses grounded and avoids the hallucination problem that comes with dumping too much data into the prompt.

In our tests on 21,000+ real surveillance events, the system responds to natural language queries in 3-5 seconds, handles multi-turn conversations across 5 intent categories, and stores only structured events rather than raw video — a 99.5% reduction in storage.

**Keywords:** Video Surveillance, Retrieval-Augmented Generation, Model Context Protocol, YOLOv8, Conversational AI, Object Tracking, Face Recognition, Natural Language Processing

---

## I. Introduction

There are over a billion surveillance cameras deployed worldwide as of 2024 [1]. Most of them still work the same way they did twenty years ago: someone sits in front of a monitor and watches. Studies show this does not work well — operator attention falls by 45% after about 20 minutes, and watching more than 4-6 feeds at once is practically impossible [1].

On the detection side, things have improved considerably. YOLOv8 [2] runs at 30+ FPS with over 90% mAP for person detection. ByteTrack [4] keeps track of people across frames without too many identity switches. InsightFace [12] paired with FAISS [27] can match faces in real time on a regular laptop GPU. These are mature, well-tested tools.

But here is the problem: all of these systems speak in bounding boxes. They can tell you that a person was detected at coordinates (x1, y1, x2, y2) with 94% confidence. They cannot tell you "Raman was in the server room for 15 minutes and then left through the back entrance." If a security operator wants to know what happened in a specific zone last night, they have to scroll through event logs or rewind hours of footage — a process that takes 20-40 minutes even with good search tools [3].

Large Language Models and RAG [16] could fix this. RAG grounds LLM responses in actual retrieved data, which helps with the hallucination problem [6]. But so far, RAG has only been applied to static text documents [6] or archived video recordings [14]. Nobody has tried it on a live, continuously-growing surveillance event stream where new events arrive every few seconds.

There is also MCP (Model Context Protocol) [15], released by Anthropic in November 2024. It gives LLMs a standard way to call external tools — run a SQL query, fetch specific data, get structured results back. As far as we can tell from the literature, no one has used MCP in a surveillance system yet.

We built Drishti (the word means "vision" in Sanskrit) to fill these gaps. Our main contributions are:

1. We built the first system where a security operator can have a back-and-forth conversation with a live surveillance system — asking questions like "where was Raman last seen?" and getting answers grounded in actual event data.

2. We designed a hybrid RAG pipeline that combines 5 MCP SQL tools (for precise database lookups) with ChromaDB vector search (for semantic matching). A context budget system caps the total data sent to the LLM at 4000 characters, which we found necessary to keep answers focused.

3. We built a pipeline that continuously converts detection events into natural language text, generates 384-dimensional embeddings using all-MiniLM-L6-v2 (running locally on CPU), and indexes them in ChromaDB. It processes about 1000 events every 60 seconds.

4. We implemented an intent classifier that sorts user queries into 5 categories — person lookup, zone queries, event search, summary requests, and general questions — and automatically routes each query to the right MCP tools.

---

## II. Related Work

### A. Object Detection and Tracking in Surveillance

YOLO-based detectors are the go-to choice for real-time surveillance. The latest version, YOLOv10 [2], removes the Non-Maximum Suppression step entirely, cutting post-processing time by 46% with almost no accuracy loss (99.2% of prior mAP). For tracking, ByteTrack [4] takes an interesting approach — it tracks both high and low-confidence detections in two separate passes, which is why it manages 77.3% MOTA with just 558 ID switches while running at 171 FPS. Kumar et al. [8] cover the full YOLO evolution from v1 to v12, and the trend is clear: each generation gets faster without giving up much accuracy.

On the anomaly detection side, Duong et al. [5] show that deep learning methods reach 94.2% accuracy for detecting fights, falls, and unauthorized entry. Pawar and Sakhare [1] get 92.3% with TAC-Net using contrastive learning. Both are strong numbers, but neither system can explain *what* it detected in plain language — the output is always a classification label and a bounding box.

### B. Face Recognition and Privacy

ArcFace [12] crossed 99% accuracy on LFW by modifying the training loss to add an angular margin penalty, which forces the model to separate faces more cleanly in embedding space. Drishti uses InsightFace, which builds on ArcFace and handles the deployment side better. Privacy is a real concern here. Wang et al. [9] traced biometric data exposure across the camera, the transmission layer, the model itself, and the database. Any of those can be a leak point. Sharma and Gupta [3] put numbers to the edge-vs-cloud tradeoff: on-device inference ran 78% faster and kept the data local. That matters legally too. GDPR and India's DPDP Act of 2023 both restrict sending biometric data off-device, which makes local processing a compliance question, not just a performance one.

The bigger issue is usability. Face recognition results currently sit behind dashboards that take training to navigate. An operator who wants to know "who entered the server room after 6 PM?" has to open the event viewer, set the zone filter, set the time filter, and scroll through rows. Nobody does that under pressure.

### C. Retrieval-Augmented Generation

Lewis et al. [16] showed that grounding LLM outputs in retrieved documents cuts down on fabricated answers. The model generates based on what it actually found, not just what it expects statistically. Huang et al. [6] surveyed dozens of RAG systems and confirmed this holds across knowledge-intensive tasks. The catch is that nearly every implementation works on static text: PDFs, documentation, wikis. Nobody has applied it to a live event stream.

VideoRAG [14] is the closest work to ours. It lets users ask natural language questions about video recordings up to 4 hours long and gets 94% query accuracy. The limitation is that it only works on pre-recorded, archived footage. You hand it a video file and it indexes the whole thing. It cannot handle a live feed where new events appear every few seconds.

Li et al. [7] review multi-object tracking methods in detail, covering everything from Kalman filters to transformers. What they do not discuss — and what no tracking paper we found discusses — is how tracking data should be stored and made searchable through natural language.

### D. Conversational AI for Surveillance

We searched extensively and could not find any published academic system that combines conversational AI with live video surveillance. The closest commercial product is CheckVideo [13], which lets users type natural language searches against recorded footage. But it is single-query — you search, get results, and start over. There is no multi-turn dialogue, no follow-up questions, no conversation context.

MCP [15] was released by Anthropic in November 2024 as a standard protocol for connecting LLMs to external tools. It is new enough that we found zero papers applying it to any surveillance use case.

Table I compares what existing systems can and cannot do.

### TABLE I: Comparison with Existing Approaches

| Capability | Traditional CCTV | Cloud AI (AWS Rekognition) | Frigate NVR | VideoRAG [14] | CheckVideo [13] | **Drishti** |
|---|---|---|---|---|---|---|
| Real-time Detection | Manual | Yes | Yes | No (archived) | Yes | **Yes** |
| Multi-Object Tracking | No | Limited | Yes | No | Limited | **Yes (ByteTrack)** |
| Face Recognition | No | Yes | No | No | No | **Yes (InsightFace)** |
| Natural Language Query | No | No | No | Yes (archived) | Search only | **Multi-turn dialogue** |
| RAG Pipeline | No | No | No | Yes | No | **Yes (hybrid MCP+vector)** |
| Local/Edge Processing | Yes | No (cloud) | Yes | N/A | No (cloud) | **Yes** |
| Zone Monitoring | Basic motion | Limited | Yes | No | Limited | **Advanced (polygon)** |
| Context Budget Mgmt | N/A | N/A | N/A | No | N/A | **Yes (4000 char)** |
| PDF Report Generation | No | No | No | No | No | **Yes (LLM-generated)** |

---

## III. System Architecture

Drishti follows a microservices architecture comprising three independently deployable services communicating over HTTP REST and Server-Sent Events (SSE), with PostgreSQL as the shared persistent data layer. Fig. 1 illustrates the overall system architecture.

### Fig. 1: System Architecture

```
+------------------------------------------------------------+
|              FRONTEND (React + Vite, Port 3000)            |
|  Dashboard | Cameras | Events | Zones | Faces | Analytics |
|  Chat (Conversational AI) | Settings | Login               |
+---------------+----------------------------+---------------+
                |                            |
         /api/v1 proxy                /intel proxy
                |                            |
+---------------v-----------+  +-------------v---------------+
|  BACKEND SERVICE          |  |  INTELLIGENCE SERVICE       |
|  (FastAPI, Port 8000)     |  |  (FastAPI, Port 8100)       |
|                           |  |                             |
|  +---------------------+ |  |  +------------------------+ |
|  | AI Detection Pipeline| |  |  | Query Processor        | |
|  | (per-camera threads) | |  |  | (5 intents + entities) | |
|  |                      | |  |  +------------------------+ |
|  | YOLOv8n Detection    | |  |  | MCP Tool Router        | |
|  | ByteTrack Tracking   | |  |  | (5 SQL-backed tools)   | |
|  | InsightFace + FAISS  | |  |  +------------------------+ |
|  | MediaPipe Pose       | |  |  | ChromaDB Vector Search | |
|  | Zone Checker         | |  |  | (all-MiniLM-L6-v2)    | |
|  +----------+----------+ |  |  +------------------------+ |
|             |             |  |  | Context Builder        | |
|  +----------v----------+ |  |  | (budget: 4000 chars)   | |
|  | Event Queue         | |  |  +------------------------+ |
|  | (thread-safe, 1000) | |  |  | LLM Generation         | |
|  +----------+----------+ |  |  | (Ollama Cloud API)     | |
|             |             |  |  +------------------------+ |
+-------------+-------------+  +-------------+---------------+
              |                              |
              |     +------------------+     | (read-only)
              +---->|   PostgreSQL     |<----+
                    |   (Port 5432)    |
                    |   5 tables:      |
                    |   users, cameras |
                    |   zones, events  |
                    |   faces          |
                    +------------------+
```

### A. AI Detection Pipeline

Each camera feed is processed by a dedicated `DrishtiProcessor` thread executing the following sequential pipeline per frame:

**1) Object Detection**: YOLOv8n (6 MB nano variant) detects persons in each frame, outputting bounding boxes with confidence scores. CUDA acceleration is auto-detected with CPU fallback.

**2) Multi-Object Tracking**: ByteTrack assigns persistent track IDs through a two-stage association process with track activation threshold of 0.25 and a lost-track buffer of 60 frames (~2 seconds at 30 FPS).

**3) Face Recognition**: InsightFace (buffalo_l model) extracts 512-dimensional face embeddings from detected person crops. FAISS IndexFlatIP performs inner-product similarity search against the enrolled face database. A novel two-tier threshold system addresses the practical challenge of preventing duplicate enrollment:
- Registered faces (ground truth): similarity threshold of 0.35 (lenient matching)
- Auto-detected faces: similarity threshold of 0.50 (strict matching)
- Enrollment block: similarity > 0.30 to any registered face prevents auto-enrollment

**4) Pose Estimation**: MediaPipe Pose classifies posture as standing, sitting, or lying based on relative joint positions. Sitting is detected when |knee_y - hip_y| < 0.5 * |hip_y - shoulder_y|; lying when bounding box width > height * 1.2.

**5) Zone Checking**: A 6-point intersection algorithm tests whether a detection overlaps defined zone polygons. Six check points per bounding box (bottom center, center, bottom left/right, mid left/right) are evaluated using cv2.pointPolygonTest(), capturing edge cases missed by single-point approaches. Zone types include restricted (severity 9), loitering (timer-based, severity 5-7), and standard entry/exit tracking.

**6) Event Generation**: State-change detection fires events only when track identity, posture, or zone membership changes, with configurable cooldown intervals (default 5 seconds) to prevent event flooding. Events are queued in a thread-safe queue (maxsize 1000) and drained to PostgreSQL by a background asyncio task at 10 Hz, with simultaneous SSE broadcast to connected frontends.

Fig. 4 shows the detection pipeline running on a live camera feed with all overlays visible.

### Fig. 4: Live Camera Feed with Detection Overlays

<!-- [SCREENSHOT: LIVE CAMERA FEED] -->
<!-- Take a screenshot of the Cameras page showing: -->
<!--   - Live MJPEG stream with YOLOv8 bounding boxes around detected persons -->
<!--   - ByteTrack IDs displayed on each box (e.g., #12, #15) -->
<!--   - Face recognition labels (e.g., "Raman (F0001)") -->
<!--   - Zone polygon boundaries visible on the feed -->
<!--   - Detection confidence percentages -->
<!-- Crop to just the camera view, not the full browser window -->
<!-- Export as 300 dpi PNG -->

*Fig. 4. Live camera feed showing YOLOv8 detection boxes, ByteTrack IDs, face recognition labels, and zone polygon boundaries.*

Fig. 5 shows the interactive zone editor where operators define restricted and loitering zones by drawing polygons directly on the camera feed.

### Fig. 5: Interactive Zone Editor

<!-- [SCREENSHOT: ZONE EDITOR] -->
<!-- Take a screenshot of the Zones page showing: -->
<!--   - Camera feed with a polygon being drawn or already drawn -->
<!--   - Zone type label visible (restricted / loitering) -->
<!--   - Zone name visible -->
<!--   - Multiple zones on the same camera if possible -->
<!-- Crop to the zone editor area -->

*Fig. 5. Interactive zone editor with polygon drawing on live camera feed for defining restricted and loitering zones.*

### B. Event Embedding Pipeline

The intelligence service maintains a continuously synchronized vector representation of all surveillance events, enabling semantic search over the entire event history. Fig. 2 illustrates the pipeline.

### Fig. 2: Event Embedding Pipeline

```
PostgreSQL (events table)
        |
        | SELECT * WHERE id > last_synced_id
        | LIMIT 1000 (every 60 seconds)
        v
  event_to_text(row)
  "[2026-03-07 19:09:51] Zone Entry event
   (severity 4) on Lobby Camera: Person
   entered Reception Desk. Face ID F0005
   (Neha), posture standing, Zone:
   Reception Desk (loitering)."
        |
        v
  all-MiniLM-L6-v2 (local ONNX)
  384-dimensional embedding
  (runs 100% on CPU, no API calls)
        |
        v
  ChromaDB (persistent storage)
  Collection: "surveillance_events"
  Document ID: "event_{id}"
  Metadata: {event_type, severity,
    camera_id, zone_name, face_id,
    person_name, timestamp}
```

The `event_to_text()` function converts structured database rows into natural language descriptions that capture temporal, spatial, identity, and severity information. This semantic representation enables the embedding model to capture meaningful relationships between events (e.g., associating "restricted breach" events with zone names and person identities).

The all-MiniLM-L6-v2 model generates 384-dimensional embeddings using ONNX runtime, requiring no API calls and running entirely on CPU. The model weights (~79 MB) are cached locally after first download. Batch processing of 1000 events per 60-second cycle ensures the vector store remains within one minute of real-time.

### C. RAG + MCP Query Pipeline

The core innovation of Drishti is the hybrid query pipeline that combines the precision of SQL database queries (via MCP tools) with the semantic understanding of vector search (via ChromaDB), unified under a context budget system. Fig. 3 illustrates the complete flow.

### Fig. 3: RAG + MCP Query Pipeline

```
User Query: "Where was Raman last seen?"
        |
        v
+-------------------+
| Query Processor   |
| Intent: PERSON_   |
|   LOOKUP          |
| Entities:         |
|   name="Raman"    |
|   time=default    |
+--------+----------+
         |
    +----+----+
    |         |
    v         v
+--------+ +----------+
| MCP    | | ChromaDB |
| Tools  | | Vector   |
|        | | Search   |
| SQL:   | | k=8 docs |
| SELECT | |          |
| FROM   | | Semantic |
| events | | matching |
| WHERE  | |          |
| name   | |          |
| ILIKE  | |          |
| Raman  | |          |
+---+----+ +----+-----+
    |            |
    v            v
+-------------------+
| Context Builder   |
| Budget: 4000 chars|
| MCP: <=1500 chars |
| Vector: remainder |
+--------+----------+
         |
         v
+-------------------+
| LLM Generation    |
| (Ollama Cloud)    |
| System prompt +   |
| combined context +|
| chat history +    |
| user query        |
+--------+----------+
         |
         v
Response: "Raman (F0001) has
377 sightings. Last seen on
2026-03-07 at 22:15:38 on
Phone 1. Zones visited:
Main Entrance (45), Lobby
Area (32), Reception (28)."
```

**1) Query Processor**: Each user message is classified into one of five surveillance-specific intents using keyword pattern matching and entity extraction. Table II details the classification scheme.

### TABLE II: Intent Classification and Tool Routing

| Intent | Trigger Patterns | Extracted Entities | MCP Tools Invoked |
|---|---|---|---|
| PERSON_LOOKUP | Person names, face IDs (F\d{3,5}), "where is", "track", "find" | person_name, face_id | tool_person_tracker() |
| ZONE_QUERY | Zone names, "restricted", "breach", "entry", "loitering" | zone_name, event_type, time_range | tool_zone_monitor() + tool_recent_events() |
| EVENT_SEARCH | Event type keywords, "show me", "list", "recent", "alerts" | event_type, severity, time_range | tool_recent_events() + tool_event_stats() |
| SUMMARY | "summary", "overview", "total", "statistics", "report" | time_range | tool_event_stats() + tool_zone_monitor() |
| GENERAL | Default (unmatched queries) | time_range | tool_event_stats() + tool_recent_events() |

Entity extraction identifies person names (matched against the face database), face IDs (regex pattern F\d{3,5}), zone names (matched against zone database), event types (mapped to database event_type values), and time ranges (parsed from expressions like "today", "last 24 hours", "yesterday", "this week").

**2) MCP Tool Execution**: Based on the detected intent, 1-2 MCP tools execute parameterized SQL queries against PostgreSQL. Five tools are implemented:

- **tool_event_stats**: Aggregates event counts by type, severity distribution, and peak activity hours within a time window.
- **tool_person_tracker**: Retrieves sighting count, last-seen location, zone visit history, and movement timeline for a specific person or face ID.
- **tool_zone_monitor**: Returns zone entry counts, breach history, loitering statistics, and busiest time periods for specified zones.
- **tool_recent_events**: Fetches the most recent events matching filters on event type, zone, person, and time range (default limit: 10).
- **tool_occupancy**: Extracts occupancy data from event metadata, including people counts and zone-level occupancy breakdowns.

**3) Context Budget System**: A key design decision is the strict context budget that prevents LLM prompt overflow:
- Per-tool character limit: 1,500 characters
- Per-tool row limit: 10 rows
- Total context budget: 4,000 characters across all tools combined

The `_budget_combine()` function prioritizes MCP tool output (precise, factual data) and fills remaining budget with vector search results (semantic context). This approach ensures the LLM receives focused, relevant context rather than being overwhelmed by the full event database.

**4) Vector Search**: In parallel with MCP tool execution, the user query is embedded and searched against ChromaDB (k=8 nearest neighbors). Retrieved documents provide semantic context that may capture relevant events not directly matched by SQL filters.

**5) LLM Generation**: The combined context (MCP tool output + vector search documents), conversation history (max 20 turns), and system prompt are sent to the LLM (primary: devstral-2:123b via Ollama Cloud API, fallback: qwen3.5:397b). The system prompt instructs the LLM to generate plain-text responses grounded in the provided surveillance data, citing sources where appropriate.

**6) Conversation Memory**: Each chat session maintains in-memory conversation history, enabling multi-turn dialogue. Users can ask follow-up questions that build on prior context (e.g., "Where was Raman last seen?" followed by "What zone was that in?" followed by "Any other people there at the same time?").

---

## IV. Implementation

Drishti is implemented as three FastAPI microservices with a React frontend, deployable on consumer hardware. Table III summarizes the technology stack.

### TABLE III: Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Object Detection | YOLOv8n (Ultralytics) | Real-time person detection at 30 FPS |
| Multi-Object Tracking | ByteTrack (Supervision) | Persistent track IDs across frames |
| Face Recognition | InsightFace (buffalo_l) + FAISS | 512-dim embedding extraction + similarity search |
| Pose Estimation | MediaPipe | Standing/Sitting/Lying classification |
| Backend API | FastAPI (async, Python 3.12) | REST API + SSE event streaming |
| Database | PostgreSQL 15 + asyncpg | Structured event, camera, zone, and face storage |
| Vector Store | ChromaDB (persistent) | Semantic search over surveillance events |
| Embeddings | all-MiniLM-L6-v2 (ONNX) | 384-dim local embeddings, CPU-only |
| LLM Inference | Ollama Cloud API | Natural language generation (devstral-2:123b) |
| LLM Framework | LangChain | RAG chain orchestration |
| Frontend | React 18 + Vite + TailwindCSS | 9-page dashboard with real-time updates |
| Video Input | OpenCV + yt-dlp | RTSP, IP cameras, YouTube, webcam support |
| Report Generation | fpdf2 | Branded PDF intelligence reports |
| Authentication | JWT (python-jose) + bcrypt | Token-based auth with role-based access control |

The system was developed and tested on a consumer laptop with an NVIDIA GPU (6-8 GB VRAM). All video processing, object detection, face recognition, and embedding generation execute locally without cloud API dependencies. Only LLM inference uses an external API (Ollama Cloud), which can optionally be replaced with a local Ollama instance for fully air-gapped deployments.

The backend codebase comprises approximately 3,100 lines of Python across 37 modules; the intelligence service comprises approximately 2,800 lines across 35 modules. The frontend contains approximately 4,500 lines of JavaScript/JSX across 30 components.

Video source support includes RTSP cameras (NVR/DVR), USB webcams, HTTP MJPEG streams (IP cameras), and YouTube live streams (via yt-dlp). The frame grabber implements a bounded queue (maxsize 50) with latest-frame-only extraction for HTTP MJPEG sources, ensuring real-time freshness by manually parsing JPEG boundary markers (FFD8/FFD9).

Fig. 6 shows the main dashboard of the Drishti frontend, which provides a real-time overview of all cameras, recent events, and key performance indicators.

### Fig. 6: Drishti Dashboard

<!-- [SCREENSHOT: DASHBOARD] -->
<!-- Take a screenshot of the Dashboard page showing: -->
<!--   - KPI cards at the top (total events, active cameras, people detected, alerts) -->
<!--   - Recent events feed / event list -->
<!--   - Camera preview grid (small thumbnails of active cameras) -->
<!--   - Dark theme visible (drishti-* color palette) -->
<!-- Full page screenshot -->

*Fig. 6. Drishti dashboard showing real-time KPI cards, recent event feed, and camera preview grid.*

---

## V. Evaluation and Results

### A. AI Pipeline Performance

We tested the detection and tracking pipeline on live indoor camera feeds over multiple sessions. Table IV reports what we measured.

### TABLE IV: AI Pipeline Performance

| Metric | Result | Measurement Condition |
|---|---|---|
| Detection Accuracy | ~92% mAP | YOLOv8n on person class, indoor environment |
| Detection Speed | 30 FPS | Per camera, NVIDIA GPU with CUDA |
| Tracking Stability | <5% ID switches | ByteTrack over continuous 30-min sessions |
| Face Recognition Accuracy | ~95% | InsightFace buffalo_l on enrolled faces, controlled lighting |
| Face Enrollment Precision | Zero duplicates | Two-tier threshold system preventing false enrollments |
| Zone Alert Latency | <300 ms | Time from zone entry to event generation |
| Pose Classification | ~90% | Standing/Sitting on clearly visible persons |

In practice, the two-tier threshold system (Section III-A) did not produce any duplicate face enrollments during our testing. The registered threshold at 0.35 was lenient enough to match the same person from different angles, while the 0.50 threshold for auto-detected faces kept distinct people from getting merged.

### B. RAG Pipeline Performance

The intelligence service was evaluated on 21,000+ real surveillance events generated from multiple camera feeds over an extended testing period. Table V reports the RAG pipeline metrics.

### TABLE V: RAG Pipeline Performance

| Metric | Result |
|---|---|
| Query Response Time | 3-5 seconds (end-to-end) |
| Events Processed | 21,000+ |
| Event Sync Throughput | 1,000 events per 60-second batch |
| Vector Store Size | 21,000+ documents in ChromaDB |
| Embedding Dimension | 384 (all-MiniLM-L6-v2) |
| MCP Tool Execution Time | 200-500 ms per tool |
| Context Budget Utilization | Avg. ~2,800 / 4,000 characters |
| Conversation History | Up to 20 turns per session |
| Model Fallback Rate | <5% (primary model availability) |
| Storage vs. Raw Video | 99.5% reduction |

The 3-5 second response time is dominated by LLM inference (~2-3 seconds); MCP tool execution and vector search complete within 500 ms combined. The context budget system consistently utilizes 60-80% of the 4,000-character budget, indicating effective balance between information density and LLM focus.

### C. Qualitative Evaluation

Table VI presents representative query-response examples demonstrating the system's conversational capabilities across different intent categories.

### TABLE VI: Example Query-Response Interactions

| Query | Intent | Response Summary |
|---|---|---|
| "Where was Raman last seen?" | PERSON_LOOKUP | "Raman (F0001) has 377 sightings. Last seen on 2026-03-07 at 22:15:38 on Phone 1. Zones visited: Main Entrance (45), Lobby Area (32), Reception Desk (28)." |
| "Any breaches in the server room?" | ZONE_QUERY | "3 restricted zone breaches detected in Server Room today. 2 by unknown individuals, 1 by Raman (F0001) at 14:22." |
| "Give me today's summary" | SUMMARY | "Total events: 2,760. By type: zone_entry (890), detection (750), occupancy_summary (480). Peak hours: 19:00 (340 events), 20:00 (280 events)." |
| "Show recent loitering alerts" | EVENT_SEARCH | Lists 10 most recent loitering events with timestamps, camera names, zone names, person identities, and loitering durations. |

Multi-turn dialogue works through in-memory session history. For example, after asking "Where was Raman last seen?" the user can follow up with "What zone was that in?" and the system correctly resolves "that" to the previously discussed person. Fig. 7 shows a real multi-turn conversation from the Drishti chat interface.

### Fig. 7: Multi-Turn Chat Interface

<!-- [SCREENSHOT: CHAT INTERFACE — MOST IMPORTANT SCREENSHOT] -->
<!-- Take a screenshot of the Chat page showing: -->
<!--   - At least 3-4 messages in a conversation -->
<!--   - A person tracking query ("Where was Raman last seen?") -->
<!--   - The system's response with zone names, timestamps, sighting counts -->
<!--   - A follow-up question ("What zone was that in?" or "Any breaches?") -->
<!--   - The system's follow-up response showing context retention -->
<!--   - Chat input box at the bottom -->
<!--   - Session list sidebar if visible -->
<!-- This is the KEY screenshot — it proves the conversational AI works -->

*Fig. 7. Multi-turn conversational query in the Drishti chat interface showing person tracking across zones with source-cited responses.*

### D. Comparison with Existing Systems

Table VII compares Drishti against existing surveillance platforms on a feature-by-feature basis.

### TABLE VII: Feature Comparison with Existing Systems

| Feature | Traditional CCTV | Cloud AI (AWS) | Frigate NVR | CheckVideo [13] | **Drishti** |
|---|---|---|---|---|---|
| NL Querying | No | No | No | Single-query search | **Multi-turn dialogue** |
| RAG Pipeline | No | No | No | No | **Hybrid MCP + vector** |
| MCP Tool Integration | No | No | No | No | **5 SQL-backed tools** |
| Context Budget | N/A | N/A | N/A | N/A | **4000 char managed** |
| Local AI Processing | Yes | No (cloud) | Yes | No (cloud) | **Yes** |
| Face Recognition | No | Yes | No | No | **Yes (two-tier)** |
| Zone Monitoring | Basic motion | Limited | Polygon | Limited | **Advanced polygon** |
| Real-time Alerts | Basic | Yes | Yes | Yes | **Yes (SSE)** |
| PDF Intelligence Reports | No | No | No | No | **Yes (LLM-generated)** |
| Storage Efficiency | Low (raw video) | Medium | Medium | Medium | **High (99.5% reduction)** |

The system also generates PDF intelligence reports from chat sessions. Fig. 8 shows an example report with an LLM-generated executive summary.

### Fig. 8: PDF Intelligence Report (Optional)

<!-- [SCREENSHOT: PDF REPORT — OPTIONAL, only if page space allows] -->
<!-- Take a screenshot or PDF preview showing: -->
<!--   - Drishti branded header on the PDF -->
<!--   - Executive summary section (LLM-generated) -->
<!--   - Session Q&A transcript section -->
<!--   - Metadata (session ID, date, number of messages) -->
<!-- Include only if you have room — skip if tight on pages -->

*Fig. 8. PDF intelligence report generated from a chat session with LLM-generated executive summary and full Q&A transcript.*

---

<!-- ============================================================ -->
<!-- FIGURE SUMMARY (8 total — 3 diagrams + 5 screenshots):      -->
<!--                                                              -->
<!-- Fig. 1 — System architecture diagram         (Section III)   -->
<!-- Fig. 2 — Event embedding pipeline diagram    (Section III-B) -->
<!-- Fig. 3 — RAG + MCP query pipeline diagram    (Section III-C) -->
<!-- Fig. 4 — SCREENSHOT: Live camera feed        (Section III-A) -->
<!-- Fig. 5 — SCREENSHOT: Zone editor             (Section III-A) -->
<!-- Fig. 6 — SCREENSHOT: Dashboard               (Section IV)    -->
<!-- Fig. 7 — SCREENSHOT: Chat interface          (Section V-C)   -->
<!-- Fig. 8 — SCREENSHOT: PDF report (OPTIONAL)   (Section V-D)   -->
<!--                                                              -->
<!-- PAGE LAYOUT GUIDE (IEEE A4 double-column):                   -->
<!-- Page 1: Title, Authors, Abstract, Keywords, Intro start      -->
<!-- Page 2: Rest of Intro, Related Work start                    -->
<!-- Page 3: Rest of Related Work + Table I                       -->
<!-- Page 4: System Architecture + Fig. 1 + Fig. 2                -->
<!-- Page 5: RAG Pipeline + Fig. 3 + Table II + Fig. 4 + Fig. 5  -->
<!-- Page 6: Implementation (Table III) + Fig. 6 + Eval start     -->
<!-- Page 7: Eval (Tables IV-VII) + Fig. 7 + Fig. 8 + Discussion -->
<!-- Page 8: Rest of Discussion + Conclusion + References         -->
<!-- ============================================================ -->

## VI. Discussion

### A. Why the Context Budget Matters

Flooding the LLM with the full event database was the first thing we tried. It did not work. With 21,000+ events in the prompt, the model started pulling whatever looked vaguely relevant. Loitering alerts from Camera 1 turned up in answers about Camera 2, timestamps from unrelated shifts got mixed into summaries for a specific person. The 4000-character cap came out of that failure. We landed on 1500 characters per tool, 10 rows per tool, and most real queries end up using about 2800 characters, which in practice feels like the right amount of context without overwhelming the model.

The SQL-plus-vector combination took longer to justify. Pure SQL is exact. It returns what you queried and nothing else. That is fine until a user asks about something that does not map cleanly to a database column. A vector search for "server room breach" might also pull up a loitering alert from the same corridor eight minutes earlier, which is exactly the kind of context a security operator needs. We kept both because dropping either one made the answers noticeably worse.

### B. The Two-Tier Threshold Problem

This one frustrated us for a while. The face recognition system kept creating duplicate entries. Someone registered as "Raman" at a front-facing angle would show up as a brand new person "F0023" when the camera caught them from the side. We tried tightening the similarity threshold globally, but that caused a different problem: the system stopped matching people it should have recognized.

What ended up working was splitting the threshold. Registered faces (where we have ground truth) get matched at 0.35, which is loose enough to handle angle changes. Auto-detected faces use 0.50, tight enough to avoid merging two different people. We also added a hard block: if a new face is even 0.30 similar to someone already registered, the system will not auto-enroll it. After all three rules were in place, duplicates stopped.

Most face recognition papers skip this problem entirely. They test on LFW or similar benchmarks where every face is enrolled manually with clean, labeled data. In a real deployment where the system enrolls faces on its own, duplicate prevention is one of the first things that breaks.

### C. Privacy by Architecture

Detection, tracking, face recognition, pose estimation, embedding generation: all of it runs on the local machine. Video frames exist only in RAM and never leave the device. The one exception is the user's text query, which gets sent to Ollama Cloud for LLM inference. But that query contains no video, no face embeddings, no biometric data. Just a sentence like "where was Raman last seen?"

We should be honest about the limits of this. The text query could include a person's name, which is technically personal data. And we have not gone through a formal GDPR or DPDP Act compliance audit. But compared to platforms like AWS Rekognition that require streaming raw video to cloud servers, keeping everything local is a meaningfully better starting point [9].

### D. What Does Not Work Well Yet

The system has real limitations that we want to be upfront about:

1. Our test laptop has 6-8 GB of GPU VRAM, which limits us to 2-4 camera feeds running simultaneously. More cameras would need a dedicated GPU server.

2. The first ChromaDB sync is slow. With 21,000 events, it takes about 21 minutes (1000 events per 60-second batch). After that, real-time sync keeps up fine, but the cold start is painful.

3. Intent classification is keyword-based, not ML-based. It works for the 5 categories we defined, but ambiguous queries like "show me Raman's alerts in the lobby" (person + zone + event) sometimes route to the wrong tool.

4. Answer quality depends heavily on the LLM. We use devstral-2:123b as the primary model with qwen3.5:397b as fallback. Some models give better answers than others, and we have not done a systematic comparison.

5. Chat history lives in memory. If the intelligence service restarts, all conversation sessions are lost. This is fine for testing but would need persistent storage in production.

---

## VII. Conclusion and Future Work

We set out to answer a simple question: can a security operator talk to a surveillance system the way they would talk to a colleague? Based on our experience building and testing Drishti, the answer is yes — with some caveats.

If we had to pick one thing that made the biggest difference, it would be the hybrid retrieval. SQL tools return exact numbers and timestamps. Vector search catches related events that the SQL query would miss. Separately, each one is incomplete. Together, the answers got noticeably better. The 4000-character context budget surprised us. We expected more data would mean better answers, but the opposite was true. Limiting what the LLM sees forced the system to be selective, and that made the responses sharper.

We tested on 21,000+ events from real camera sessions. Queries come back in 3-5 seconds, follow-up questions work most of the time, and the storage numbers are hard to argue with: structured events take up 99.5% less space than raw video. The structured form is also more useful in practice because you can actually search through it, which is something you cannot do with hours of footage sitting on a hard drive.

The system is not production-ready. The limitations we listed in Section VI are real, and some of them (like the keyword-based intent classifier and in-memory session storage) would need to be fixed before anyone deploys this in an actual security operation.

For future work, the most impactful addition would be voice input — a security guard should be able to ask questions hands-free. We are also looking at cross-camera tracking, where the face ID from one camera is matched across all other feeds to build a complete movement timeline. On the infrastructure side, Docker packaging and an ML-based intent classifier are on the list. Longer term, we want to explore behavior analytics — using temporal patterns to predict incidents before they happen, not just report them after.

---

## References

[1] A. B. Pawar and S. R. Sakhare, "Intelligent Video Surveillance Using Deep Learning," *International Journal of Advanced Research in Science*, Vol. 11, No. 5, 2024.

[2] A. Wang, H. Chen, L. Liu, et al., "YOLOv10: Real-Time End-to-End Object Detection," *Proceedings of Neural Information Processing Systems (NeurIPS)*, 2024.

[3] M. Sharma and K. Gupta, "Analyzing Surveillance Videos in Real-Time Using Artificial Intelligence," *International Journal on Recent and Innovation Trends in Computing and Communication*, 2024.

[4] Y. Zhang, P. Sun, Y. Jiang, et al., "ByteTrack: Multi-Object Tracking by Associating Every Detection Box," *European Conference on Computer Vision (ECCV)*, 2022.

[5] H. T. Duong, V. T. Hoang, et al., "Deep Learning-Based Anomaly Detection in Video Surveillance: A Survey," *IEEE Access*, May 2023.

[6] Y. Huang, et al., "A Survey on Retrieval-Augmented Text Generation for Large Language Models," *ACM Computing Surveys*, Apr. 2024.

[7] J. Li, X. Zhang, et al., "Multi-Object Tracking Review: Retrospective and Emerging Trends," *Artificial Intelligence Review*, Springer, 2025.

[8] S. Kumar, A. Singh, et al., "Comprehensive Review of Recent Developments in Visual Object Detection Based on Deep Learning," *Artificial Intelligence Review*, Springer, 2025.

[9] M. Wang, et al., "Toward a Privacy-Preserving Face Recognition System: A Survey of Leakages and Solutions," *ACM Computing Surveys*, 2024.

[10] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, "You Only Look Once: Unified, Real-Time Object Detection," *IEEE CVPR*, 2016.

[11] N. Wojke, A. Bewley, and D. Paulus, "Simple Online and Realtime Tracking with a Deep Association Metric (DeepSORT)," *IEEE ICIP*, 2017.

[12] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive Angular Margin Loss for Deep Face Recognition," *IEEE/CVF CVPR*, 2019.

[13] CheckVideo, "Natural Language Search in Video Surveillance: What It Is and Why It Matters," *Industry Report*, 2025.

[14] HKU Data Science Lab, "VideoRAG: Chat with Your Videos," *arXiv Preprint*, 2025.

[15] Anthropic, "Model Context Protocol (MCP) Specification," Nov. 2024.

[16] P. Lewis, E. Perez, A. Piktus, et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," *NeurIPS*, 2020.

[17] I. Goodfellow, Y. Bengio, and A. Courville, *Deep Learning*, MIT Press, 2016.

[18] R. Szeliski, *Computer Vision: Algorithms and Applications*, 2nd Ed., Springer, 2022.

[19] A. Geron, *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow*, 3rd Ed., O'Reilly, 2022.

[20] S. J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023.

[21] D. Jurafsky and J. H. Martin, *Speech and Language Processing*, 3rd Ed. (Draft), Stanford, 2024.

[22] Ultralytics, "YOLOv8 Documentation," 2024. Available: https://github.com/ultralytics/ultralytics

[23] Ollama, "Get Up and Running with Large Language Models Locally," 2024. Available: https://ollama.ai

[24] ChromaDB, "Chroma: The AI-Native Open Source Embedding Database," 2024. Available: https://www.trychroma.com

[25] InsightFace, "InsightFace: 2D and 3D Face Analysis Project," 2024. Available: https://github.com/deepinsight/insightface

[26] LangChain, "LangChain: Build Context-Aware Reasoning Applications," 2024. Available: https://www.langchain.com

[27] Meta AI, "FAISS: A Library for Efficient Similarity Search," 2024. Available: https://github.com/facebookresearch/faiss

[28] Google MediaPipe, "MediaPipe Pose Estimation," 2024. Available: https://ai.google.dev/edge/mediapipe

[29] FastAPI, "FastAPI: Modern, Fast Web Framework for Building APIs," 2024. Available: https://fastapi.tiangolo.com

[30] W. Reimers and I. Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," *EMNLP*, 2019.
