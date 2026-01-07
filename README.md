# IntelliCam AI 🎥🤖

> **Your Cameras Can Finally Answer Questions - Just Ask in Plain English**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/react-%2320232a.svg?style=flat&logo=react&logoColor=%2361DAFB)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)

**IntelliCam AI** is an intelligent surveillance system that transforms passive cameras into conversational AI assistants. Have natural, multi-turn conversations about live and recorded surveillance data - like ChatGPT for your security cameras.

![Project Banner](https://via.placeholder.com/1200x400/0066cc/ffffff?text=IntelliCam+AI+-+Conversational+Surveillance+Intelligence)

---

## 🌟 Key Features

### 🗣️ **Real-Time Conversational AI** (Core Innovation)
- Have **natural, multi-turn conversations** with your surveillance system
- Ask questions about **live feeds** and get instant responses
- AI **remembers context** across the conversation
- Get **proactive insights** and pattern suggestions
- **Real-time streaming** updates during conversation

### 🎯 **Intelligent Detection**
- **YOLOv8/v9/v10** object detection (person, vehicle, objects)
- **Real-time processing** at 10-15 FPS per camera
- **Multi-camera support** (10+ cameras simultaneously)
- **Smart alerts** with custom rule-based triggers
- **Zone-based monitoring** for restricted areas

### 💬 **Advanced Query Capabilities**
- **Natural language queries** - no complex syntax needed
- **RAG-powered semantic search** over detection history
- **MCP integration** for structured database queries
- **Historical analysis** with pattern recognition
- **Local LLM** (Ollama/vLLM) - privacy-first AI

### 📊 **Real-Time Dashboard**
- **Live video feeds** with bounding box overlays
- **Interactive chat interface** for conversational queries
- **Alert panel** with severity-based notifications
- **Detection timeline** for historical review
- **Camera management** interface

---

## 🚀 Quick Start

### Example Conversations

```
User: "What's happening right now on all cameras?"
AI: "3 cameras active. Camera 1: 7 people. Camera 2: 12 people + unattended bag alert ⚠️. Camera 3: 5 vehicles."

User: "Tell me more about that bag alert"
AI: "Bag detected at 14:23:15 on Camera 2. Unattended for 2 minutes. 3 people walked past. Need action?"

User: "Show me who left it"
AI: [Shows footage + person detected at 14:22:50]
```

```
User: "How busy was the entrance yesterday afternoon?"
AI: "142 people detected 12-6 PM. Peak: 3-4 PM with 37 people. 48% increase vs average."

User: "Were there any alerts during that time?"
AI: "2 alerts: Crowd threshold at 3:15 PM, Extended dwell time at 3:42 PM. Both resolved."
```

---

## 📚 Documentation

Comprehensive documentation is available in the `/docs` folder:

- **[PROJECT_DOCUMENTATION_BASIC.md](./docs/PROJECT_DOCUMENTATION_BASIC.md)** - Complete system documentation (basic implementation)
  - System architecture
  - Component breakdown
  - Technology stack
  - Setup and installation guide
  - API specifications
  - Real-time conversational AI implementation

- **[PROJECT_DOCUMENTATION_ADVANCED.md](./docs/PROJECT_DOCUMENTATION_ADVANCED.md)** - Advanced features and security
  - Encrypted video streaming (TLS 1.3 / DTLS-SRTP)
  - Blockchain audit trail (Polygon/Ethereum)
  - Zero-trust architecture
  - Cryptographic implementation
  - Production deployment guide

- **[PROJECT_SYNOPSIS.md](./docs/PROJECT_SYNOPSIS.md)** - Academic project synopsis
  - Project overview and objectives
  - Problem statement
  - Proposed solution
  - Implementation methodology
  - Expected outcomes

---

## 🛠️ Technology Stack

### Core Technologies

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Backend** | FastAPI (Python 3.10+) | High-performance async API |
| **Frontend** | React / HTML+CSS+Jinja2 | Real-time dashboard |
| **AI Detection** | YOLOv8/v9/v10 (Ultralytics) | Object detection |
| **LLM** | Ollama (Llama3/Mistral) | Natural language understanding |
| **RAG** | SentenceTransformers + ChromaDB | Semantic search |
| **Database** | OpenSearch | Detection logs & analytics |
| **Vector DB** | ChromaDB / Qdrant | Embedding storage |
| **MCP** | Custom Python Implementation | LLM tool integration |
| **Real-time** | WebSocket (Socket.IO) | Live updates |
| **Deployment** | Docker + Docker Compose | Containerization |

### Advanced Technologies (Optional)

- **Encryption**: TLS 1.3, AES-256-GCM, DTLS-SRTP
- **Blockchain**: Polygon/Ethereum, Solidity smart contracts
- **Key Management**: HashiCorp Vault
- **Decentralized Storage**: IPFS
- **Security**: OAuth2/OIDC, JWT, RBAC

---

## 💻 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Web Dashboard (React)                        │  │
│  │  • Live Feeds + Detection Overlays                   │  │
│  │  • Conversational AI Chat Interface                  │  │
│  │  • Real-time Alerts Panel                            │  │
│  │  • Detection History Timeline                        │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                    WebSocket (Real-time)
                            │
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              FastAPI Backend                         │  │
│  │  • REST API Endpoints                                │  │
│  │  • WebSocket Manager                                 │  │
│  │  • Conversational AI Manager                         │  │
│  │  • Custom MCP Server                                 │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   AI/ML      │    │  MCP LAYER   │    │  DATA LAYER  │
│              │    │              │    │              │
│ • YOLO       │    │ • Custom     │    │ • OpenSearch │
│ • LLM        │    │   MCP Tools  │    │ • Vector DB  │
│ • RAG        │    │ • Database   │    │ • Storage    │
│ • Alerts     │    │   Queries    │    │              │
└──────────────┘    └──────────────┘    └──────────────┘
```

---

## 🎯 Use Cases

### 1. **Smart Security**
- Real-time threat detection and alerts
- Conversational incident investigation
- Pattern-based anomaly detection

### 2. **Retail Analytics**
- Customer behavior tracking and analysis
- Dwell time and crowd monitoring
- Natural language business insights

### 3. **Industrial Safety**
- Safety compliance monitoring
- PPE detection and alerts
- Incident reporting and analysis

### 4. **Smart Cities**
- Traffic flow monitoring
- Public safety surveillance
- Event management and crowd control

---

## 📋 Prerequisites

### System Requirements

- **OS**: Linux (Ubuntu 20.04+), macOS, or Windows 10+
- **RAM**: 16GB minimum (32GB recommended for local LLM)
- **GPU**: NVIDIA GPU with 8GB+ VRAM (optional but recommended)
- **Storage**: 50GB free space

### Software Requirements

- Python 3.10 or higher
- Node.js 18 or higher (for React frontend)
- Docker & Docker Compose (optional)
- Git

---

## 🔧 Installation

### Quick Setup (Coming Soon)

```bash
# Clone repository
git clone https://github.com/ramanyadav9/IntelliCam-AI.git
cd IntelliCam-AI

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Download YOLO model
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"

# Setup databases
docker-compose up -d opensearch chromadb

# Setup local LLM
ollama pull llama3:8b

# Start backend
python main.py

# Frontend setup (new terminal)
cd ../frontend
npm install
npm start
```

### Detailed Setup

See [PROJECT_DOCUMENTATION_BASIC.md](./docs/PROJECT_DOCUMENTATION_BASIC.md#setup-and-installation) for comprehensive setup instructions.

---

## 🎬 Demo

### Phone Camera Setup (for Demo)

1. **Install IP Webcam app** on Android phone
2. **Start server** in the app
3. **Add camera** to IntelliCam AI dashboard
4. **Start streaming** and chatting with AI!

**Alternative**: Use any RTSP/HTTP camera stream

---

## 🌐 API Endpoints

### REST API

```
POST   /api/v1/cameras              # Add new camera
GET    /api/v1/cameras              # List all cameras
GET    /api/v1/detections           # Query detections
GET    /api/v1/alerts               # Get alerts
POST   /api/v1/chat                 # Send chat message
```

### WebSocket Events

```
connect                              # Connect to WebSocket
frame_with_detections               # Receive real-time detections
alert                               # Receive real-time alerts
conversation_update                 # Receive chat updates
```

See [API Documentation](./docs/PROJECT_DOCUMENTATION_BASIC.md#api-specifications) for complete API reference.

---

## 🤝 Contributing

Contributions are welcome! This is a final year academic project, but improvements and suggestions are appreciated.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📊 Project Status

🚧 **Status**: Active Development (Final Year Project)

### Completed ✅

- [x] Project planning and architecture design
- [x] Comprehensive documentation
- [x] Technology stack selection
- [x] Conversational AI design

### In Progress 🔄

- [ ] Backend implementation (FastAPI)
- [ ] YOLO detection engine
- [ ] MCP server implementation
- [ ] Frontend dashboard
- [ ] RAG pipeline setup

### Planned 📅

- [ ] Multi-camera testing
- [ ] Performance optimization
- [ ] Docker deployment
- [ ] Advanced security features (optional)
- [ ] Blockchain integration (optional)

---

## 🏆 Unique Selling Points

1. **🗣️ Real-Time Conversational AI** - First surveillance system with ChatGPT-like natural conversations
2. **🔒 Privacy-First** - Local LLM processing, no cloud dependency
3. **💰 Cost-Effective** - Uses phone cameras for demo, open-source AI models
4. **🚀 Cutting-Edge Tech** - MCP, RAG, YOLO, real-time streaming
5. **🔧 Extensible** - Modular architecture, blockchain-ready

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Raman**
- Email: ramantaklya9@gmail.com
- GitHub: [@ramanyadav9](https://github.com/ramanyadav9)

**Project Supervisor**: [Supervisor Name]
**Institution**: [Your Institution Name]

---

## 🙏 Acknowledgments

- **Ultralytics** for YOLOv8 object detection
- **FastAPI** for the excellent web framework
- **Ollama** for easy local LLM deployment
- **OpenSearch** for powerful search and analytics
- **Anthropic** for Model Context Protocol (MCP) specification
- **Open source community** for amazing tools and libraries

---

## 📞 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/ramanyadav9/IntelliCam-AI/issues)
- **Discussions**: [GitHub Discussions](https://github.com/ramanyadav9/IntelliCam-AI/discussions)
- **Email**: ramantaklya9@gmail.com

---

## 📈 Future Roadmap

### Short-term (Next 3 months)
- Complete core implementation
- Multi-camera stress testing
- Performance optimization
- Demo preparation

### Long-term (6+ months)
- Encrypted video streaming (TLS 1.3)
- Blockchain audit trail (Polygon)
- Mobile app (React Native)
- Edge deployment (NVIDIA Jetson)
- Cloud deployment (AWS/GCP/Azure)

---

## 🎓 Academic Information

**Project Type**: Final Year Project
**Academic Year**: 2025-2026
**Field**: Computer Science & Engineering
**Focus Areas**: AI/ML, Computer Vision, Natural Language Processing, Real-time Systems

For complete academic documentation, see [PROJECT_SYNOPSIS.md](./docs/PROJECT_SYNOPSIS.md)

---

## ⚖️ Disclaimer

This is an academic project developed for educational purposes. The system is designed as a proof-of-concept and demonstration of AI capabilities in surveillance technology. For production deployments, additional security hardening, testing, and compliance measures are required.

---

<div align="center">

### ⭐ Star this repository if you find it helpful!

**Built with ❤️ by Raman**

[Report Bug](https://github.com/ramanyadav9/IntelliCam-AI/issues) · [Request Feature](https://github.com/ramanyadav9/IntelliCam-AI/issues) · [Documentation](./docs/)

</div>
