# Drishti - Experimental Test Cases

Reference document for all experiments needed before research paper submission.
Each test case is self-contained: purpose, prerequisites, exact queries/steps, metrics, and output format.

**Services required:** Backend (:8000), Intelligence Service (:8100), PostgreSQL (:5432)
**Scripts location:** `drishti/tests/experiments/` (to be created)
**Script dependencies:** `httpx`, `asyncpg`, `numpy`, `tabulate` (add to a `requirements-test.txt`)

---

## TC-1: Query Response Time Benchmark

**Purpose:** Measure end-to-end RAG pipeline latency over 50 queries to report mean, median, standard deviation, and 95% confidence interval in the paper.

**Endpoint:** `POST http://localhost:8100/chat`

**Prerequisites:**
- Intelligence service running on :8100
- Backend running on :8000 (needed for DB)
- Database has real events from camera session
- ChromaDB synced (run `POST /rag/sync` or wait for auto-sync)

**Warm-up:** Run 5 throwaway queries before the timed run to eliminate cold-start latency from Ollama Cloud connection pooling and model loading. Warm-up results are discarded.

**Request format:**
```json
{
  "message": "<query>",
  "session_id": null,
  "model_preference": "fast"
}
```

**Important:** Each query uses `session_id: null` (stateless) to avoid growing context inflating latency over time. Queries run sequentially with no delay between them.

**50 Test Queries (10 per intent):**

All queries are designed to trigger their intended intent based on the keyword-based classifier in `query_processor.py`. The classifier priority order is: face_ids/person_keywords > zone_keywords > summary_keywords > event_keywords/event_types > general.

### Person Lookup (10)
| # | Query | Trigger keyword(s) |
|---|-------|--------------------|
| 1 | Who was seen in the last hour? | "who" |
| 2 | Show me all movements of F0001 | face ID "F0001" |
| 3 | Which person was near the corridor today? | "person" |
| 4 | Has F0002 been spotted anywhere? | face ID "F0002" |
| 5 | List all known faces today | "face" |
| 6 | When was the last time F0001 appeared on camera? | face ID "F0001" |
| 7 | Who is the most frequently seen visitor? | "who", "visitor" |
| 8 | Show me the face history for F0003 | "face", face ID "F0003" |
| 9 | Track the movements of person F0003 | "person", face ID |
| 10 | Who entered the building this morning? | "who" |

### Zone Query (10)
| # | Query | Trigger keyword(s) |
|---|-------|--------------------|
| 11 | What happened in the server room today? | "room" |
| 12 | Show me all activity in the restricted zone | "zone" |
| 13 | How busy was the main entrance area today? | "entrance", "area" |
| 14 | Which zone had the most activity? | "zone" |
| 15 | Any activity in the restricted area last hour? | "area" |
| 16 | What is the current occupancy of the lab room? | "room" |
| 17 | List everything that happened in the lobby | "lobby" |
| 18 | Describe the traffic through the exit gate | "exit", "gate" |
| 19 | How many entries were logged for the building zone? | "zone" |
| 20 | What zones had the most movement today? | "zone" |

### Summary (10)
| # | Query | Trigger keyword(s) |
|---|-------|--------------------|
| 21 | Give me a summary of today's events | "summary" |
| 22 | How many total events happened today? | "how many", "total" |
| 23 | What are the statistics for this session? | "statistics" |
| 24 | Show me an overview of all camera activity | "overview" |
| 25 | What is the total count of all events? | "total", "count" |
| 26 | What was the peak activity hour? | "stats" implied, "total" |
| 27 | Give me the total number of events by type | "total" |
| 28 | Show me the stats for today | "stats" |
| 29 | How many events were recorded overall? | "how many" |
| 30 | Report on overall system activity today | "report" |

### Event Search (10)
| # | Query | Trigger keyword(s) |
|---|-------|--------------------|
| 31 | Show me all restricted breach events | "breach", "restricted" |
| 32 | Were there any loitering alerts today? | "loitering", "alert" |
| 33 | List the most recent detection events | "detection" |
| 34 | What incidents happened in the last 30 minutes? | "incident" |
| 35 | Show me all high-severity alert events | "alert" |
| 36 | Any security breach events triggered today? | "breach" |
| 37 | List all loitering alert events this week | "loitering", "alert" |
| 38 | What breach incidents occurred today? | "breach", "incident" |
| 39 | Show me every restricted event logged | "restricted", "event" |
| 40 | Find all detection and alert events | "detection", "alert" |

### General (10)
| # | Query | Why general |
|---|-------|-------------|
| 41 | How does the surveillance system work? | No trigger keywords |
| 42 | What can you tell me about the security setup? | No trigger keywords |
| 43 | Is everything normal right now? | No trigger keywords |
| 44 | What should I be concerned about? | No trigger keywords |
| 45 | Describe the current situation | No trigger keywords |
| 46 | Any updates I should know about? | No trigger keywords |
| 47 | What is happening right now? | No trigger keywords |
| 48 | Can you help me understand what is going on? | No trigger keywords |
| 49 | Are there any patterns worth noting? | No trigger keywords |
| 50 | What is the current status of things? | No trigger keywords |

**Metrics to compute:**
- Mean response time (ms)
- Median response time (ms)
- Standard deviation (ms)
- Min / Max (ms)
- 95th percentile (ms)
- 95% confidence interval for the mean
- Per-intent average (5 values)

**Output format:**
```
Overall (50 queries): mean=X ms, median=X ms, std=X ms, min=X ms, max=X ms, p95=X ms
95% CI: [X, X] ms
Per-intent averages:
  Person Lookup: avg=X ms
  Zone Query:    avg=X ms
  Summary:       avg=X ms
  Event Search:  avg=X ms
  General:       avg=X ms
```

**Script:** `test_query_response_times.py`

---

## TC-2: Intent Classification Confusion Matrix

**Purpose:** Evaluate accuracy of the keyword-based intent detection system. Produces a 5x5 confusion matrix for the paper.

**Method:** Uses the same 50 queries from TC-1. Runs each query through `process_query()` from `app.rag.query_processor` and compares detected intent vs expected intent.

**Important — classifier behavior:** The classifier is keyword-based with a fixed priority:
1. Face IDs (`F0001` pattern) or person keywords (`who`, `person`, `face`, `people`, etc.) → `person_lookup`
2. Zone keywords (`zone`, `area`, `room`, `entrance`, `exit`, `lobby`, `gate`, `building`) → `zone_query`
3. Summary keywords (`summary`, `overview`, `report`, `total`, `how many`, `count`, `statistics`, `stats`) → `summary`
4. Event keywords (`alert`, `breach`, `loitering`, `detection`, `event`, `incident`, `restricted`) or extracted event types → `event_search`
5. Nothing matches → `general`

Queries in TC-1 are crafted to contain keywords that trigger their intended intent. If mismatches occur, they represent genuine classifier limitations (e.g., keyword overlap, priority conflicts).

**The 5 Intents:**
1. `person_lookup` — queries about specific people or face IDs
2. `zone_query` — queries about specific zones or areas
3. `summary` — requests for overviews, counts, statistics
4. `event_search` — queries about specific event types (breaches, alerts)
5. `general` — everything else

**Ground Truth Labels:**
- Queries 1-10: `person_lookup`
- Queries 11-20: `zone_query`
- Queries 21-30: `summary`
- Queries 31-40: `event_search`
- Queries 41-50: `general`

**Note on edge cases:** Some queries may trigger a different intent due to keyword priority. For example, a query containing both "people" and "zone" will be classified as `person_lookup` (higher priority). These misclassifications are real system behavior and should be reported as-is in the confusion matrix — they represent areas for classifier improvement.

**Metrics to compute:**
- 5x5 confusion matrix
- Overall accuracy (%)
- Per-intent precision, recall, F1-score
- Macro-averaged F1

**Output format:**
```
Confusion Matrix:
                  Predicted
                  PL    ZQ    SUM   ES    GEN
Actual PL       [  X     X     X     X     X  ]
       ZQ       [  X     X     X     X     X  ]
       SUM      [  X     X     X     X     X  ]
       ES       [  X     X     X     X     X  ]
       GEN      [  X     X     X     X     X  ]

Overall Accuracy: XX%
Per-intent P/R/F1:
  person_lookup:  P=X.XX  R=X.XX  F1=X.XX
  zone_query:     P=X.XX  R=X.XX  F1=X.XX
  summary:        P=X.XX  R=X.XX  F1=X.XX
  event_search:   P=X.XX  R=X.XX  F1=X.XX
  general:        P=X.XX  R=X.XX  F1=X.XX
Macro F1: X.XX
```

**Script:** `test_intent_classification.py`

---

## TC-3: MCP-only vs ChromaDB-only vs Hybrid Retrieval Comparison

**Purpose:** Demonstrate that the hybrid approach (MCP SQL tools + ChromaDB vector search) outperforms either source alone.

**Method:** Run 20 queries three times each with different retrieval modes:
- **(a) MCP-only:** SQL tools provide context, no vector search
- **(b) ChromaDB-only:** Vector similarity search, no SQL tools
- **(c) Hybrid:** Both sources combined (current default)

**Implementation note:** The current RAG pipeline (`pipeline.py`) always runs both MCP tools and ChromaDB. To enable mode switching, the test script must either:
- **(Option A — Recommended):** Add a `retrieval_mode` query parameter to the `ChatRequest` model and `pipeline.py` that skips MCP or ChromaDB based on the value (`mcp_only`, `chroma_only`, `hybrid`). This is a small code change (~10 lines).
- **(Option B):** Call MCP tools and ChromaDB retriever independently in the test script (bypass the chat endpoint) and feed context directly to the LLM.

The script should implement Option A by temporarily patching the pipeline.

**Scoring rubric** (used by 2 independent raters for inter-rater reliability):

| Score | Relevance | Completeness |
|-------|-----------|-------------|
| 5 | Directly answers with specific data (names, counts, timestamps) | All relevant information included |
| 4 | Answers the question with mostly specific data | Most key info present, minor gaps |
| 3 | Partially relevant, some vague or generic statements | Some important details missing |
| 2 | Tangentially related, mostly generic | Major information gaps |
| 1 | Off-topic or wrong information | Almost no useful information |

**Raters:** At least 2 team members score independently. Report Cohen's kappa for inter-rater agreement.

**20 Test Queries:**
| # | Query | Why chosen |
|---|-------|-----------|
| 1 | How many people were detected today? | Needs SQL COUNT — MCP advantage |
| 2 | What happened near the server room at 2pm? | Needs semantic search — ChromaDB advantage |
| 3 | Show me F0001's movements and any alerts | Needs both: person SQL + semantic events |
| 4 | Which zone had the most breaches? | SQL aggregation needed |
| 5 | Describe any suspicious activity today | Semantic understanding needed |
| 6 | Total events by severity level | Pure SQL query |
| 7 | Was anyone loitering near the entrance? | Semantic + zone SQL |
| 8 | How many unique people visited the lab? | SQL COUNT DISTINCT |
| 9 | What were the most critical incidents? | Semantic ranking of severity |
| 10 | Track F0002 from morning to evening | Person SQL + time range |
| 11 | Any unusual patterns in zone entries? | Semantic pattern recognition |
| 12 | How busy was camera 1 compared to camera 2? | SQL comparison |
| 13 | Summarize all restricted zone breaches | Both: SQL count + semantic details |
| 14 | Who was the last person seen in the corridor? | SQL ORDER BY + person lookup |
| 15 | Describe the security situation this afternoon | Semantic summary |
| 16 | Count of loitering alerts per zone | SQL GROUP BY |
| 17 | What happened right before the breach at 3pm? | Temporal semantic search |
| 18 | List all people detected on camera 2 | SQL + face lookup |
| 19 | Any correlations between zones and incidents? | Semantic analysis |
| 20 | Give me peak hours and who was present | SQL aggregation + person data |

**Metrics to compute:**
- Average relevance per strategy (MCP / ChromaDB / Hybrid)
- Average completeness per strategy
- Combined score = (relevance + completeness) / 2
- % of queries where Hybrid >= both single sources
- % of queries where MCP-only was sufficient (score >= 4)
- % of queries where ChromaDB-only was sufficient (score >= 4)
- Cohen's kappa for inter-rater agreement

**Output format:**
```
Strategy Comparison (20 queries, 2 raters):
                  Relevance (avg)   Completeness (avg)   Combined (avg)
MCP-only:         X.X               X.X                  X.X
ChromaDB-only:    X.X               X.X                  X.X
Hybrid:           X.X               X.X                  X.X

Hybrid wins: XX/20 queries (XX%)
MCP-only sufficient: XX/20 queries
ChromaDB-only sufficient: XX/20 queries
Cohen's kappa: X.XX
```

**Script:** `test_retrieval_comparison.py` (runs all 60 queries, outputs responses for manual scoring)

---

## TC-4: Face Recognition Accuracy

**Purpose:** Measure precision and recall of face recognition on enrolled faces during a real session.

**Method:**
1. Before session: register 3-5 known faces via `POST /api/v1/faces`
2. During 30-min session: each enrolled person appears on camera multiple times
3. Record the entire session video (screen recording or camera feed saved) for post-session ground truth review
4. After session: query events where `face_id IS NOT NULL` and cross-check against ground truth

**Ground truth collection protocol:**
- Record the camera feed or screen during the session (use OBS or similar)
- After session: review the recording and log every appearance using this format:
  ```
  HH:MM:SS, Camera Name, Person Name, Action (enter/exit/pass-through)
  ```
- Use a tolerance window of +/- 5 seconds when matching ground truth to system events
- Save ground truth as `drishti/tests/experiments/ground_truth/face_gt.csv`

**Metrics to compute:**
- Per-person: true positives, false positives, false negatives
- Per-person precision, recall, F1
- Overall precision: TP / (TP + FP)
- Overall recall: TP / (TP + FN)
- Overall F1-score
- Mis-identification rate: how often Person A was labeled as Person B
- Note: with 3-5 enrolled faces, sample size is small — acknowledge this limitation in the paper

**Output format:**
```
Face Recognition Results (N enrolled faces, M total detection events):

Per-person:
  F0001 (Raman):    TP=X  FP=X  FN=X  Precision=X.XX  Recall=X.XX  F1=X.XX
  F0002 (Person2):  TP=X  FP=X  FN=X  Precision=X.XX  Recall=X.XX  F1=X.XX
  F0003 (Person3):  TP=X  FP=X  FN=X  Precision=X.XX  Recall=X.XX  F1=X.XX

Overall: Precision=X.XX  Recall=X.XX  F1=X.XX
Mis-identification rate: X.X%
Auto-detected (unknown) faces: X
```

**Script:** `test_face_recognition_accuracy.py` (queries DB, loads ground truth CSV, computes metrics)

---

## TC-5: Tracking ID Switch Analysis

**Purpose:** Count how often ByteTrack reassigns IDs to the same person (ID switches) during a session.

**Method:**
1. Query all `state_change` events from the session (these fire when face_id changes on a track)
2. Query `occupancy_summary` events for track continuity data
3. Classify each ID switch into two categories:
   - **Fragmentation** (gap < 5s): tracker briefly lost the person — this is a true failure
   - **Expected re-identification** (gap >= 5s): person left frame and returned — normal behavior

**Scenarios that cause ID switches:**
- Person leaves frame and re-enters (new track_id assigned) — expected
- Occlusion (person hidden behind object, tracker loses them) — fragmentation
- Camera transition (different camera = different tracker) — expected

**Metrics to compute:**
- Total state_change events in session
- Total ID switches (same face_id, different track_id)
- Fragmentation count (gap < 5s) — true tracker failures
- Expected re-ID count (gap >= 5s) — normal behavior
- Fragmentation rate per minute
- ID switches per unique person
- Average track duration before switch (seconds)

**Output format:**
```
Tracking Analysis (session duration: X minutes):

Total state_change events: X
Total ID switches: X
  Fragmentation (<5s gap): X  (XX%)
  Expected re-ID (>=5s gap): X  (XX%)
Fragmentation rate: X.XX per minute

Per-person switches:
  F0001 (Raman):   X switches (X fragmentation, X re-ID)
  F0002 (Person2): X switches (X fragmentation, X re-ID)
  Unknown faces:   X switches

Average track duration before switch: X.X seconds
Track continuity rate: X.X%
```

**Script:** `test_id_switches.py`

---

## TC-6: Storage Analysis

**Purpose:** Compare actual system storage usage vs estimated raw video storage to demonstrate efficiency.

**Method:** Measure actual sizes on disk after the 30-min session:
- PostgreSQL: `drishti_db` total size via `SELECT pg_database_size('drishti_db')`
- ChromaDB: `intelligence-service/data/chromadb/` directory size
- FAISS index: `backend/data/faces_clean/index.faiss` + `meta.pkl`
- Face crops: `backend/data/faces_clean/crops/` directory size

**Raw video estimate assumptions (state explicitly in paper):**
- Bitrate: 2 Mbps per camera (H.264, 720p, 15fps — typical municipal surveillance)
- Formula: `bitrate_mbps x duration_seconds x num_cameras / 8 = MB`
- Cite source for bitrate assumption (e.g., Axis Communications white paper or similar)

**Metrics to compute:**
- PostgreSQL DB size (MB)
- ChromaDB size (MB)
- FAISS index size (MB)
- Face crops size (MB)
- Total system storage (MB)
- Total events stored (count)
- Bytes per event
- Estimated raw video size (MB) for same duration/cameras
- Storage reduction ratio (raw video / system storage)

**Output format:**
```
Storage Analysis:

Component           | Size (MB) | % of Total
--------------------|-----------|----------
PostgreSQL DB       | X.XX      | XX%
ChromaDB vectors    | X.XX      | XX%
FAISS index         | X.XX      | XX%
Face crops          | X.XX      | XX%
--------------------|-----------|----------
Total               | X.XX      | 100%

Events stored: X
Bytes per event: X

Raw video estimate (X cameras, X minutes, 2 Mbps/cam): X.XX MB
Storage reduction: XXx (system uses X.X% of raw video equivalent)
```

**Script:** `test_storage_stats.py`

---

## TC-7: Chat Interaction Screenshots

**Purpose:** Capture real UI screenshots for paper figures showing the conversational surveillance interface.

**Method:** Manually run queries through the frontend chat UI and capture screenshots.

**Screenshots to capture:**

| # | Screenshot | Query to use | What it demonstrates |
|---|-----------|-------------|---------------------|
| 1 | Person lookup | "Who was seen in the last hour?" | Person tracking via conversational query |
| 2 | Zone analysis | "Show me all activity in the restricted zone" | Zone-based surveillance intelligence |
| 3 | Alert query | "Show me all restricted breach events" | Security event retrieval |
| 4 | Summary | "Give me a summary of today's events" | System overview capability |
| 5 | Multi-turn | Follow-up: "Tell me more about that breach" | Multi-turn dialogue with context memory |
| 6 | Report generation | Click "Generate Report" button | PDF report feature |

**Requirements:**
- Browser at 1920x1080 resolution
- Dark theme (default Drishti theme)
- Real data visible (not mock/empty states)
- Crop to show relevant UI section for paper figures

**Output:** 6 PNG files saved to `docs/screenshots/`

**Tool:** Browser DevTools screenshot (Ctrl+Shift+P > "Capture screenshot") or Windows Snipping Tool

---

## Running Order

Recommended sequence after data collection session:

1. **TC-6** first (storage) — quick, no API calls needed
2. **TC-2** next (intent classification) — validates query processor, no LLM needed
3. **TC-5** next (ID switches) — DB query only
4. **TC-4** next (face recognition) — DB query + ground truth CSV
5. **TC-1** then (response times) — runs 5 warm-up + 50 timed LLM queries
6. **TC-3** then (retrieval comparison) — runs 60 LLM queries, needs manual scoring after
7. **TC-7** last (screenshots) — manual, do after verifying system works well

---

## Notes

- All scripts use `httpx` for async HTTP requests to the services
- TC-2 imports `process_query()` directly from the intelligence service (Python import, not HTTP)
- TC-6 uses `asyncpg` for PostgreSQL size queries
- Each script outputs results to both console and a JSON file in `drishti/tests/experiments/results/`
- Query numbering is consistent across TC-1 and TC-2 (same 50 queries, reused)
- TC-3 requires a small code change to `pipeline.py` to support `retrieval_mode` parameter — script documents the exact lines to modify
- Face recognition ground truth (TC-4) must be collected during the session via recording + post-session annotation
- Sample sizes are small (3-5 faces, 50 queries) — acknowledge limitations in the paper
- Report 95% confidence intervals where applicable (TC-1 latency, TC-4 accuracy)
