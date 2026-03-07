# Drishti: Real-time Object Tracking and

# Conversational AI for Intelligent Video

# Surveillance

## Project Synopsis

## Of Major Project

```
Submitted to
G H Raisoni College of Engineering & Management Nagpur,
In partial fulfillment of the requirement for the award of degree of
```
## Bachelor of Technology

```
In
Computer Science and Engineering
```
```
Submitted by
Raman Yadav Manshinder Singh
Kartik Karmore Raj Loniya
Ruturaj Tayade
```
```
Under the guidance of
Prof. Hemlata Kosare
(Guide)
```
## Department of Computer Science and Engineering

```
G H Raisoni College of Engineering & Management Nagpur
(Formerly Known as G H Raisoni Institute of Engineering &Technology, Nagpur)
(Approved by AICTE, New Delhi and Recognized by DTE, Maharashtra)
An Autonomous Institute Affiliated to Rashtrasant Tukadoji Maharaj Nagpur University, Nagpur
Accredited by NAAC with A+ Grade
Session: 2025 - 2026
```

```
G H Raisoni College of Engineering & Management Nagpur
(Formerly Known as G H Raisoni Institute of Engineering &Technology, Nagpur)
(Approved by AICTE, New Delhi and Recognized by DTE, Maharashtra)
An Autonomous Institute Affiliated to Rashtrasant Tukadoji Maharaj Nagpur University, Nagpur
Accredited by NAAC with A+ Grade
```
We, the below mentioned students of Final year Computer Science and Engineering
Department, wish to undergo the project titled **'Drishti: Real-time Object Tracking and
Conversational AI for Intelligent Video Surveillance'** under the guidance of **Prof.
Hemlata Kosare** for the **session 2025 - 26.**

```
Roll No. Name of Student Signature
50 Raman Yadav
14 Manshinder Singh
1 Kartik Karmore
49 Raj Loniya
62 Ruturaj Tayade
```
```
Prof. Hemlata Kosare
(Guide)
Assistant Professor
Department of Computer
Science and Engineering
```
```
Dr. Sonali Ridhorkar
HOD
Department of Computer
Science and Engineering
```
```
Dr. Minakshee Chandankhede
Project Incharge
Assistant Professor
Department of Computer
Science and Engineering
```

## Index

- 1. Introduction
- 2. Literature Survey
- 3. Problem Statement
- 4. Objective of Project
- 5. Design/Block Diagram
- 6. Expected Results & Discussion
- 7. Work plan
- 8. References


---

## 1. Introduction

Surveillance systems play a critical role in ensuring safety and security in public and private spaces. According to a report by IHS Markit, there are over 1 billion surveillance cameras installed worldwide as of 2024, and this number is projected to grow significantly. Traditional CCTV-based surveillance systems rely heavily on manual monitoring, requiring security personnel to continuously observe multiple camera feeds. This approach is inefficient, error-prone, and often leads to missed critical events due to human fatigue and information overload. Studies have shown that after just 20 minutes of continuous monitoring, a human operator's attention drops by over 45%, making it nearly impossible to effectively monitor more than 4-6 camera feeds simultaneously.

The rapid advancement of Artificial Intelligence (AI) and Deep Learning has opened new possibilities for automating surveillance tasks. Modern object detection algorithms such as YOLO (You Only Look Once) have achieved real-time performance with high accuracy, enabling systems to automatically detect people, vehicles, and objects in video feeds without human intervention. The YOLO family of detectors, particularly YOLOv8 and YOLOv10, can process video frames at 30+ FPS while maintaining detection accuracy above 90% mAP (mean Average Precision) on standard benchmarks like COCO. Multi-object tracking algorithms like ByteTrack further enhance these systems by assigning persistent identities to detected objects across frames, enabling trajectory analysis and behavior understanding.

Face recognition technology has also matured significantly, with models like InsightFace achieving over 99% accuracy on benchmark datasets such as LFW (Labeled Faces in the Wild). When combined with efficient similarity search using vector indexing libraries like FAISS (Facebook AI Similarity Search), real-time face identification becomes feasible even on consumer-grade hardware.

However, despite these technological advancements, a significant gap remains in how users interact with surveillance systems. Most existing systems present information through complex dashboards, alert panels, and manual search interfaces that require extensive training to operate. The emergence of Large Language Models (LLMs) and conversational AI has created an opportunity to bridge this gap. Technologies like Retrieval-Augmented Generation (RAG) allow LLMs to answer questions based on specific, domain-relevant data by retrieving context from vector databases before generating responses.

**Drishti** (meaning "vision" or "sight" in Sanskrit) is an AI-based intelligent video surveillance system designed to overcome these limitations by integrating real-time object detection, tracking, and conversational artificial intelligence. The system automatically analyzes live video feeds to detect and track people, vehicles, and objects without continuous human supervision. All AI processing is performed locally on-premises, ensuring data privacy and compliance with regulations such as GDPR and India's Digital Personal Data Protection (DPDP) Act, 2023.

A unique feature of Drishti is its conversational AI interface, which allows users to interact with the surveillance system using natural language queries. Instead of manually searching footage, users can ask questions such as _"Are there any people near the entrance right now?"_ or _"Show me vehicles detected in the last 10 minutes"_ or _"What triggered the alert at 2 AM?"_. The system uses a RAG pipeline with ChromaDB as the vector database and a local LLM (via Ollama) to provide contextual, accurate responses. This multi-turn conversational capability means users can ask follow-up questions like _"Show me more details"_ or _"What happened before that?"_, making surveillance systems more intuitive, efficient, and user-friendly.

The system architecture follows a microservices design with three main layers: (1) an AI/ML layer for real-time detection, tracking, face recognition, and pose estimation; (2) a backend application layer built with FastAPI for API management, event processing, and intelligence services; and (3) a React-based frontend dashboard providing live camera feeds, zone management, event timelines, and the conversational chat interface. The data layer uses PostgreSQL for structured data, ChromaDB for vector embeddings, and MinIO for media storage.


---

## 2. Literature Survey

### Paper 1: Intelligence Video Surveillance Using Deep Learning

**Authors:** A. B. Pawar, S. R. Sakhare

**Year:** 2024

**Venue:** International Journal of Advanced Research in Science, Vol. 11, No. 5

**Summary:** This work presents an intelligent surveillance framework using deep learning techniques for object detection and anomaly detection. The proposed system introduces the TAC-Net framework for anomaly detection using contrastive learning, achieving 92.3% accuracy. The CNN-RNN hybrid architectures are shown to outperform traditional motion-based methods by 35% in detection accuracy. The system demonstrates improved accuracy over traditional motion-based methods and reduces false alarms through semantic understanding of video scenes.

**Limitations:** The system focuses solely on automated detection and alert generation. It does not provide any natural language interaction or explanation of detected events to users. Outputs are limited to traditional dashboards with no conversational capability for operators to ask questions about detections.

---

### Paper 2: YOLOv10: Real-Time End-to-End Object Detection

**Authors:** A. Wang, H. Chen, L. Liu, et al.

**Year:** 2024

**Venue:** Proceedings of the Neural Information Processing Systems (NeurIPS), 2024

**Summary:** YOLOv10 introduces a new generation of the YOLO series for real-time end-to-end object detection. The key innovation is the elimination of the Non-Maximum Suppression (NMS) bottleneck, reducing post-processing latency by 46%. The model achieves state-of-the-art performance across various model scales, running at 30+ FPS on edge devices while maintaining 99.2% of YOLOv9's accuracy. The paper presents consistent dual assignments for NMS-free training and a holistic efficiency-accuracy driven model design strategy.

**Limitations:** YOLOv10 only detects objects and provides bounding box coordinates with class labels. It cannot explain or answer questions about detections, has no semantic understanding of "why" something was detected, and offers no integration with language models for natural language querying.

---

### Paper 3: Analyzing Surveillance Videos in Real-Time using AI

**Authors:** M. Sharma, K. Gupta

**Year:** 2024

**Venue:** International Journal on Recent and Innovation Trends in Computing and Communication

**Summary:** This survey analyzes real-time video surveillance architectures and provides a comprehensive comparison between cloud-based and edge-based processing approaches. The study highlights the significant latency reduction and privacy benefits of edge computing for video surveillance. It examines various deep learning models used in surveillance including CNNs and RNNs for activity recognition, and discusses the trade-offs between processing speed and detection accuracy.

**Limitations:** User interaction is limited to static dashboards with pre-defined views. No conversational or interactive querying mechanism is supported. The system provides no way for operators to ask natural language questions about surveillance data.

---

### Paper 4: ByteTrack: Multi-Object Tracking by Associating Every Detection Box

**Authors:** Y. Zhang, P. Sun, Y. Jiang, et al.

**Year:** 2022

**Venue:** European Conference on Computer Vision (ECCV), 2022

**Summary:** ByteTrack proposes a novel approach to multi-object tracking that associates every detection box, including low-confidence ones, rather than discarding them. The algorithm filters detected bounding boxes into high-confidence and low-confidence categories, using a two-stage association process. ByteTrack achieves a MOTA (Multi-Object Tracking Accuracy) of 77.3%, MOTP of 82.6%, and the lowest number of ID switches (558) compared to SORT and DeepSORT. It maintains a high processing speed of 171 FPS, making it suitable for real-time surveillance applications.

**Limitations:** ByteTrack provides only tracking coordinates and identities. It does not generate event descriptions, cannot interact with users, and has no capability for natural language-based querying of tracked object histories.

---

### Paper 5: Deep Learning-Based Anomaly Detection in Video Surveillance: A Survey

**Authors:** H. T. Duong, V. T. Hoang, et al.

**Year:** 2023

**Venue:** IEEE Access

**Summary:** This comprehensive survey reviews deep learning approaches for anomaly detection in video surveillance systems. The authors analyze methods including autoencoders, GANs, and attention-based models, achieving 94.2% accuracy in detecting unusual behaviors such as fights, falls, and unauthorized entry. The survey demonstrates that deep learning models significantly outperform rule-based systems for real-time anomaly detection and discusses the challenges of training data scarcity and domain adaptation.

**Limitations:** Alerts are sent as one-way notifications only. There is no interactive Q&A about anomalies, and operators cannot ask follow-up questions like "What happened before this?" Users must manually review footage after receiving an alert, with no conversational interface for context.

---

### Paper 6: VideoRAG: Chat with Your Videos

**Authors:** HKU Data Science Lab

**Year:** 2025

**Venue:** arXiv Preprint

**Summary:** VideoRAG enables users to query long recorded videos using natural language by retrieving relevant video segments before generating responses. The framework uses a Retrieval-Augmented Generation approach specifically designed for video content, handling videos up to 4 hours long with 94% query accuracy. It demonstrates the potential of combining video understanding with natural language interfaces for intuitive video exploration.

**Limitations:** The approach focuses exclusively on pre-recorded videos and does not handle real-time video streams or continuously updating data from live surveillance feeds. It is designed for offline analysis of archived content rather than real-time monitoring scenarios.

---

### Paper 7: A Survey on Retrieval-Augmented Text Generation for Large Language Models

**Authors:** Y. Huang, et al.

**Year:** 2024

**Venue:** ACM Computing Surveys

**Summary:** This survey provides a comprehensive review of Retrieval-Augmented Generation (RAG) techniques for enhancing Large Language Model outputs. The paper covers the RAG pipeline including document chunking, embedding generation, vector storage, retrieval strategies, and response generation. It discusses various retrieval methods including dense retrieval, sparse retrieval, and hybrid approaches. The survey demonstrates that RAG significantly reduces hallucinations in LLM outputs by grounding responses in retrieved factual data.

**Limitations:** The survey focuses on text-based RAG applications such as document Q&A and customer support. It does not explore real-time RAG applications for structured event data from surveillance systems or integration with live sensor data streams.

---

### Paper 8: Comprehensive Review of Recent Developments in Visual Object Detection Based on Deep Learning

**Authors:** S. Kumar, A. Singh, et al.

**Year:** 2025

**Venue:** Artificial Intelligence Review, Springer

**Summary:** This comprehensive review examines the progression of deep learning-based object detection algorithms from early CNNs to modern transformer-based architectures. It categorizes current methods into one-stage detectors (YOLO, SSD, RetinaNet) and two-stage detectors (Faster R-CNN, Cascade R-CNN), analyzing their architectural innovations, detection accuracy, computational speed, and deployment readiness. The review covers the evolution from YOLOv1 through YOLOv12, highlighting improvements in speed and accuracy at each generation.

**Limitations:** The review is focused on detection algorithms and their performance metrics. It does not address how detection outputs can be made accessible to non-technical users through natural language interfaces, nor does it consider the storage and retrieval of detection events for conversational querying.

---

### Paper 9: Toward a Privacy-Preserving Face Recognition System: A Survey of Leakages and Solutions

**Authors:** M. Wang, et al.

**Year:** 2024

**Venue:** ACM Computing Surveys

**Summary:** This survey examines the privacy challenges and solutions in face recognition systems deployed for surveillance. It covers threats across multiple operational levels including camera-level, image-level, model-level, and database-level vulnerabilities. The paper discusses privacy-preserving techniques including differential privacy, federated learning, homomorphic encryption, and edge-based processing where face data never leaves the local device. It emphasizes the growing regulatory requirements under GDPR and similar privacy laws.

**Limitations:** The survey focuses on privacy aspects of face recognition but does not address how privacy-preserving systems can be made interactive or queryable. Users still need complex interfaces to access face recognition results, with no conversational AI integration.

---

### Paper 10: Multi-Object Tracking Review: Retrospective and Emerging Trends

**Authors:** J. Li, X. Zhang, et al.

**Year:** 2025

**Venue:** Artificial Intelligence Review, Springer

**Summary:** This review provides a comprehensive analysis of multi-object tracking methods, covering both traditional approaches (Kalman filter, Hungarian algorithm) and modern deep learning-based methods (DeepSORT, ByteTrack, FairMOT). The paper discusses the tracking-by-detection paradigm, attention mechanisms for feature extraction, and transformer-based tracking architectures. It highlights that MOT has become essential in applications like intelligent transportation, video surveillance, and human-computer interaction, with recent methods achieving significant improvements in both accuracy and efficiency.

**Limitations:** The review covers tracking algorithms in isolation without considering how tracking data can be stored, indexed, and queried through natural language. There is no discussion of integrating tracking outputs with conversational AI or RAG pipelines for user-friendly access to tracking information.


---

## 3. Problem Statement

Despite technological advancements, existing surveillance systems suffer from the following limitations:

1. **Information Overload:**
    Security personnel must monitor multiple camera feeds simultaneously, leading to missed events. Studies show that after 20 minutes of continuous monitoring, operator attention drops by over 45%.

2. **Complex Surveillance Interfaces:**
    Traditional systems use complex dashboards that require training and time-consuming manual searches. Finding a specific incident can take 20-40 minutes of manual footage review.

3. **Lack of Interaction and Explanation:**
    Existing systems generate alerts but cannot explain events or answer follow-up questions. Communication is one-way only.

4. **Privacy Concerns:**
    Cloud-based surveillance systems risk sensitive data exposure and face compliance challenges with GDPR and DPDP Act 2023.

5. **Storage Inefficiency:**
    Traditional systems store over 1TB per camera per month, with 99% of footage never analyzed or reviewed.

6. **Delayed Response:**
    Threats are often discovered only after incidents occur due to lack of real-time intelligent analysis and contextual alerting.


---

## 4. Objective of the Project

**The primary objective** of this project is to design and develop an AI-based intelligent surveillance system that enables users to interact with live and recorded camera feeds using natural language and obtain real-time situational information.

The **secondary objectives** are:

- **Real-Time Object Detection:**
To detect people, vehicles, and common objects from live camera feeds using YOLOv8 with over 90% detection accuracy at 20-30 FPS.

- **Multi-Object Tracking:**
To implement persistent object tracking using ByteTrack algorithm, maintaining consistent object identities across frames with minimal ID switches.

- **Face Recognition System:**
To deploy InsightFace with FAISS indexing for real-time face detection, embedding extraction, and similarity-based identification of known individuals.

- **Conversational AI Interface:**
To allow users to ask questions in simple English about current and past surveillance events using a RAG pipeline with ChromaDB and local LLM (Ollama).

- **Privacy-Preserving Design:**
To process all video and AI data locally without using cloud services, ensuring data privacy and compliance with GDPR and DPDP Act 2023.

- **Smart Data Search:**
To store and retrieve past surveillance events using semantic search queries such as time, object type, or zone activity.

- **Zone-Based Security:**
To enable polygon-based zone definition with restricted, loitering, and counting zone types for automated alerts.

- **User-Friendly Dashboard:**
To provide a React-based dashboard showing live video feeds, detected objects, alerts, event timelines, and a conversational chat interface.


---

## 5. Design / Block Diagram

### Figure 1: System Architecture Diagram

[DIAGRAM TO BE GENERATED - See prompt below]

**Explanation:**

Figure 1 illustrates the overall system architecture of Drishti, organized into five distinct layers:

1. **Input Layer:** This is the bottom-most layer where video sources connect to the system. It supports multiple input types including RTSP cameras (NVR/DVR), USB webcams, IP cameras (HTTP streams), and pre-recorded video files for testing. The system uses OpenCV's VideoCapture to abstract different source types into a unified frame stream.

2. **AI/ML Processing Layer:** This layer is the core intelligence engine of the system. Each connected camera runs a dedicated AI processor subprocess that performs: (a) Object Detection using YOLOv8n model which processes frames at 20-30 FPS and detects 80 COCO object classes; (b) Multi-Object Tracking using ByteTrack which assigns persistent track IDs to detected objects across frames; (c) Face Recognition using InsightFace (buffalo_l model) for face detection and embedding extraction, with FAISS for fast 512-dimensional similarity search; and (d) Pose Estimation using MediaPipe for detecting postures such as standing, sitting, walking, and fallen states. The outputs from these modules feed into a Zone Checker (which validates track positions against defined zone polygons), a Track State Manager (which maintains in-memory track lifecycle), and an Event Generator (which produces structured events).

3. **Application Layer:** This layer contains two FastAPI microservices. The Main Backend (Port 8000) handles API endpoints for cameras, events, zones, faces, and chat. It manages camera processes, streams events via Server-Sent Events (SSE), and runs background workers for event aggregation. The Intelligence Service (Port 8001) handles all AI-powered query processing, including the LLM client (Ollama for local inference), the RAG pipeline (ChromaDB for vector search and context retrieval), and query processing for natural language understanding.

4. **Data Layer:** This layer manages persistent storage across multiple specialized databases. PostgreSQL stores structured data (cameras, zones, events, faces, users). ChromaDB stores vector embeddings of surveillance events for semantic similarity search. MinIO provides S3-compatible object storage for event thumbnails and snapshots.

5. **Presentation Layer:** The topmost layer is the React-based Drishti Dashboard, which includes modules for live camera feed grid with detection overlays, zone editor with interactive polygon drawing, event timeline and search interface, conversational chat panel (Drishti Chat), face manager, alerts panel, analytics reports, and settings.

The layers communicate via REST APIs and SSE (Server-Sent Events) for real-time streaming of detection events from backend to frontend.


### Figure 2: Data Flow Pipeline

[DIAGRAM TO BE GENERATED - See prompt below]

**Explanation:**

Figure 2 shows the sequential data flow through the system's processing pipeline in 8 stages:

- **Stage 1 (Frame Capture):** Video frames are captured from the source at 30 FPS and preprocessed (resized to 640x480+ resolution, converted to RGB format).
- **Stage 2 (Object Detection):** The YOLOv8n model (6MB) processes each frame to detect objects from 80 COCO classes, outputting bounding boxes with class names and confidence scores.
- **Stage 3 (Object Tracking):** ByteTrack assigns persistent track IDs to detections using a two-stage association process with high and low confidence thresholds, maintaining identity across frames.
- **Stage 4a (Face Recognition):** For person detections, InsightFace extracts 512-dimensional face embeddings, which are compared against the FAISS index to identify known individuals.
- **Stage 4b (Pose Estimation):** MediaPipe Pose analyzes person detections to classify posture (standing, sitting, walking, running, fallen).
- **Stage 5 (Zone Checking):** Track center points are checked against defined zone polygons using point-in-polygon algorithms. Violations trigger events based on zone type (restricted, loitering, counting).
- **Stage 6 (Event Generation):** Structured events are generated including track_entry, track_exit, track_snapshot, zone_violation, loitering, face_recognized, face_unknown, and anomaly events.
- **Stage 7 (Natural Language Description):** Each event is converted into a human-readable description (e.g., "Person entered the lobby at 14:30") for use by the LLM and RAG pipeline.
- **Stage 8 (Storage & Streaming):** Events are stored in PostgreSQL, embedded into ChromaDB for vector search, media saved to MinIO, and streamed to the frontend via SSE.


### Figure 3: Conversational Query Flow

[DIAGRAM TO BE GENERATED - See prompt below]

**Explanation:**

Figure 3 depicts how a user's natural language query is processed through the system:

1. The user types a query (e.g., "Show me all people in the last hour") in the chat interface.
2. The query is sent via HTTP to the FastAPI backend, which forwards it to the Intelligence Service.
3. The Intelligence Service's Query Processor parses the intent (historical_query) and extracts entities (class="person", time="last 1 hour").
4. The RAG Pipeline generates an embedding of the query using the embedding model and searches ChromaDB for semantically similar surveillance events.
5. Retrieved context (relevant events, descriptions, metadata) is combined with the original query into a structured prompt.
6. The local LLM (Ollama) receives the prompt with retrieved context and generates a natural language response grounded in actual surveillance data.
7. The formatted response (text explanation + structured data + thumbnail references) is sent back to the React dashboard.
8. The user sees a conversational response with supporting visual data and can ask follow-up questions for multi-turn dialogue.


### Prompt for Generating Block Diagrams

Use the following detailed prompt to generate the three diagrams in any diagramming tool (draw.io, Figma, Lucidchart, or AI image generator):

```
DIAGRAM 1 - "Figure 1: Drishti System Architecture"
Create a layered architecture diagram with 5 horizontal layers stacked vertically:

BOTTOM LAYER - "Input Layer" (light green background):
- 4 boxes in a row: "RTSP Camera (NVR/DVR)", "USB Webcam", "IP Camera (HTTP)", "Video File (Testing)"
- Each box has a small camera/video icon

LAYER 2 - "AI/ML Processing Layer" (light orange background):
- Title: "Drishti AI Processor (Per Camera Subprocess)"
- 4 boxes in a row: "YOLOv8n Detector", "ByteTrack Tracker", "InsightFace + FAISS", "MediaPipe Pose"
- Below them, a wide box: "Zone Checker + Track State Manager + Event Generator"
- Arrows flowing down from the 4 boxes into the wide box

LAYER 3 - "Application Layer" (light blue background):
- Two large boxes side by side:
  - Left: "Main Backend (FastAPI - Port 8000)" containing sub-boxes: "REST API Endpoints", "Camera Process Manager", "Event Stream (SSE)", "Background Workers"
  - Right: "Intelligence Service (Port 8001)" containing sub-boxes: "LLM Client (Ollama)", "RAG Pipeline (ChromaDB)", "Query Processor"
- Arrow between them labeled "Internal REST API"

LAYER 4 - "Data Layer" (light purple background):
- 3 boxes in a row: "PostgreSQL (Structured Data)", "ChromaDB (Vector Embeddings)", "MinIO (Media Storage)"

TOP LAYER - "Presentation Layer" (light yellow background):
- Title: "Drishti Dashboard (React + Vite)"
- 8 small boxes in 2 rows: "Live Feeds Grid", "Zone Editor", "Event Timeline", "Drishti Chat", "Face Manager", "Alerts Panel", "Analytics Reports", "Settings"

Arrows between layers showing data flow (upward from Input to Presentation).
Use clean, professional colors. Include the title "Figure 1: Drishti System Architecture" at the top.


DIAGRAM 2 - "Figure 2: Data Flow Pipeline"
Create a vertical flowchart showing 8 sequential stages:

Stage 1: "Frame Capture" - Video Source -> Frame Extractor -> Preprocessor (Output: RGB 640x480, 30 FPS)
Stage 2: "Object Detection" - YOLOv8n (Output: bboxes, class, confidence)
Stage 3: "Object Tracking" - ByteTrack (Output: track_id, bbox, velocity)
Stage 4: Split into two parallel paths:
  - 4a: "Face Recognition" - InsightFace + FAISS (Output: face_id, name, similarity)
  - 4b: "Pose Estimation" - MediaPipe (Output: posture classification)
Stage 5: "Zone Checking" - Point-in-polygon (Zone types: Restricted, Loitering, Counting)
Stage 6: "Event Generation" - (Events: track_entry, track_exit, zone_violation, face_recognized, anomaly)
Stage 7: "NL Description" - Human-readable text generation for LLM/RAG
Stage 8: "Storage & Streaming" - Split into: PostgreSQL, ChromaDB, MinIO, SSE Stream

Use rounded rectangles for each stage, arrows connecting them vertically.
Color code: Detection=blue, Tracking=green, Recognition=orange, Storage=purple.
Title: "Figure 2: Data Flow Pipeline"


DIAGRAM 3 - "Figure 3: Conversational Query Flow"
Create a horizontal/vertical flow showing how a user query is processed:

1. User (chat icon) -> "Natural Language Query"
2. -> React Frontend (HTTP POST)
3. -> FastAPI Backend -> Intelligence Service
4. -> Query Processor (Intent: historical_query, Entities: class=person, time=1hr)
5. -> RAG Pipeline: Query Embedding -> ChromaDB Vector Search -> Context Retrieval
6. -> LLM (Ollama): Query + Retrieved Context -> Response Generation
7. -> Formatted Response (Text + Data + Thumbnails)
8. -> React Dashboard -> User sees chat response

Show it as a circular/sequential flow. Use speech bubble icons for user query and response.
Title: "Figure 3: Conversational Query Flow"
```


---

## 6. Expected Results & Discussion

The system will perform real-time object detection on live camera feeds using AI models, accurately identifying people, vehicles, and other objects with over 90% detection accuracy. A conversational AI interface will enable users to query both live and recorded surveillance data using natural language and receive meaningful responses in real time (under 3 seconds response time). The system will generate intelligent alerts with contextual information instead of basic motion-based notifications.

**Live Features:**

Ask a Question:
- "Show me all people detected in the last 10 minutes"
- "Are there any vehicles near the entrance right now?"
- "How many people entered today?"

Multi-Turn Conversation:
- User: "Show me today's activity"
- AI: "I detected 47 people and 12 vehicles today across all cameras."
- User: "Show me just the vehicles"
- AI: [Displays vehicle timeline with timestamps and thumbnails]
- User: "Were any of them in the restricted zone?"
- AI: "Yes, 2 vehicles were detected in the restricted parking area at 14:30 and 16:45."

**Performance Metrics:**

| Metric | Expected Result |
|--------|----------------|
| Object Detection Accuracy | >90% mAP |
| Detection Speed | 20-30 FPS per camera |
| Query Response Time | <3 seconds |
| Tracking Stability | <10% ID switches |
| Face Recognition Accuracy | >85% |
| Storage Reduction | 99.5% vs raw video |
| Zone Alert Latency | <500ms |

The overall system will support multiple camera feeds and users while maintaining smooth performance and real-time updates through the dashboard. All processing is performed locally, ensuring zero data exposure to external cloud services.


---

## 7. Work plan

**Months Activities JAN' 26 FEB' 26 MAR' 26 APR' 26 MAY' 26**

**Literature Reviews** √ √
**Component Identification & Selection** √
**Designing** √ √
**Fabrication** √ √
**Experimental Analysis** √ √ √
**Testing and Debugging** √ √ √
**Preparation of Project Report** √ √
**Thesis and Poster Submission** √


---

## 8. References

### Academic Papers

[1] A. B. Pawar and S. R. Sakhare, "Intelligent Video Surveillance Using Deep Learning," *International Journal of Advanced Research in Science*, Vol. 11, No. 5, 2024.

[2] A. Wang, H. Chen, L. Liu, et al., "YOLOv10: Real-Time End-to-End Object Detection," *Proceedings of the Neural Information Processing Systems (NeurIPS)*, 2024.

[3] M. Sharma and K. Gupta, "Analyzing Surveillance Videos in Real-Time Using Artificial Intelligence," *International Journal on Recent and Innovation Trends in Computing and Communication*, 2024.

[4] Y. Zhang, P. Sun, Y. Jiang, et al., "ByteTrack: Multi-Object Tracking by Associating Every Detection Box," *European Conference on Computer Vision (ECCV)*, 2022.

[5] H. T. Duong, V. T. Hoang, et al., "Deep Learning-Based Anomaly Detection in Video Surveillance: A Survey," *IEEE Access*, May 2023.

[6] Y. Huang, et al., "A Survey on Retrieval-Augmented Text Generation for Large Language Models," *ACM Computing Surveys*, Apr. 2024.

[7] J. Li, X. Zhang, et al., "Multi-Object Tracking Review: Retrospective and Emerging Trends," *Artificial Intelligence Review*, Springer, 2025.

[8] S. Kumar, A. Singh, et al., "Comprehensive Review of Recent Developments in Visual Object Detection Based on Deep Learning," *Artificial Intelligence Review*, Springer, 2025.

[9] M. Wang, et al., "Toward a Privacy-Preserving Face Recognition System: A Survey of Leakages and Solutions," *ACM Computing Surveys*, 2024.

[10] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, "You Only Look Once: Unified, Real-Time Object Detection," *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016.

[11] N. Wojke, A. Bewley, and D. Paulus, "Simple Online and Realtime Tracking with a Deep Association Metric (DeepSORT)," *IEEE International Conference on Image Processing (ICIP)*, 2017.

[12] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive Angular Margin Loss for Deep Face Recognition," *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2019.

### Industry Reports

[13] CheckVideo, "Natural Language Search in Video Surveillance: What It Is and Why It Matters," *Industry Report*, 2025.

[14] HKU Data Science Lab, "VideoRAG: Chat with Your Videos," *arXiv Preprint*, 2025.

### Technology References

[15] Anthropic, "Model Context Protocol (MCP) Specification," Nov. 2024.

[16] P. Lewis, E. Perez, A. Piktus, et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," *Advances in Neural Information Processing Systems (NeurIPS)*, 2020.

### Books

[17] I. Goodfellow, Y. Bengio, and A. Courville, *Deep Learning*, MIT Press, 2016.

[18] R. Szeliski, *Computer Vision: Algorithms and Applications*, 2nd Edition, Springer, 2022.

[19] A. Geron, *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow*, 3rd Edition, O'Reilly Media, 2022.

[20] S. J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023.

[21] D. Jurafsky and J. H. Martin, *Speech and Language Processing*, 3rd Edition (Draft), Stanford University, 2024.

### Open Source Tools

[22] Ultralytics, "YOLOv8 Documentation," 2024. Available: https://github.com/ultralytics/ultralytics

[23] Ollama, "Get up and running with large language models locally," 2024. Available: https://ollama.ai

[24] OpenSearch Project, "OpenSearch Documentation," 2024. Available: https://opensearch.org

[25] ChromaDB, "Chroma: The AI-Native Open Source Embedding Database," 2024. Available: https://www.trychroma.com

[26] InsightFace, "InsightFace: 2D and 3D Face Analysis Project," 2024. Available: https://github.com/deepinsight/insightface

[27] Meta AI, "FAISS: A Library for Efficient Similarity Search," 2024. Available: https://github.com/facebookresearch/faiss

[28] Google MediaPipe, "MediaPipe Pose Estimation," 2024. Available: https://ai.google.dev/edge/mediapipe

[29] FastAPI, "FastAPI: Modern, Fast Web Framework for Building APIs," 2024. Available: https://fastapi.tiangolo.com

[30] React, "React: A JavaScript Library for Building User Interfaces," 2024. Available: https://react.dev