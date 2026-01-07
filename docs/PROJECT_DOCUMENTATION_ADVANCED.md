# AI-Powered Smart Surveillance System - Advanced Implementation
## Final Year Project Documentation (With Encryption & Blockchain)

**Version:** 2.0 (Advanced Implementation)
**Date:** January 6, 2026
**Author:** Raman
**Project Type:** AI + Computer Vision + Real-time Surveillance + Blockchain + Security

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Advanced System Architecture](#advanced-system-architecture)
3. [Security Layer Architecture](#security-layer-architecture)
4. [Blockchain Integration](#blockchain-integration)
5. [Encrypted Video Streaming](#encrypted-video-streaming)
6. [Component Breakdown](#component-breakdown)
7. [Advanced Data Flow](#advanced-data-flow)
8. [Technology Stack](#technology-stack)
9. [Cryptographic Implementation](#cryptographic-implementation)
10. [Setup and Installation](#setup-and-installation)

---

## Project Overview

### Executive Summary

An enterprise-grade AI-powered real-time surveillance system with military-grade encryption, blockchain-based audit trails, and tamper-proof logging. This system processes encrypted video feeds from multiple cameras, performs AI detection, generates cryptographic proofs, stores immutable logs on blockchain, and provides secure real-time dashboards with end-to-end encryption.

### Key Advanced Features

**Security & Encryption:**
- **Encrypted Video Streaming**: TLS 1.3 / DTLS-SRTP for video encryption
- **End-to-End Encryption**: Data encrypted at rest and in transit
- **Zero-Trust Architecture**: Every component authenticated
- **Secure Key Management**: Hardware Security Module (HSM) integration

**Blockchain & Integrity:**
- **Immutable Audit Trail**: Detection logs stored on blockchain
- **Cryptographic Proof**: SHA-256 hashing for tamper detection
- **Smart Contracts**: Automated alert verification
- **Decentralized Storage**: IPFS for video archival

**Enhanced AI & Intelligence:**
- **🌟 Real-Time Conversational AI**: Natural, multi-turn conversations with live and recorded surveillance data
- **Multi-Model Ensemble**: YOLO + Transformer models
- **Adversarial Robustness**: Protection against model attacks
- **Explainable AI**: Detection reasoning and confidence scores
- **Federated Learning**: Privacy-preserving model updates

**Enterprise Features:**
- **Multi-Tenant Support**: Isolated data per organization
- **Role-Based Access Control (RBAC)**: Granular permissions
- **Compliance Ready**: GDPR, DPDP Act, SOC2
- **High Availability**: Redundant services, failover

---

## Advanced System Architecture

### High-Level Security Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          SECURITY PERIMETER                                 │
│                                                                             │
│  ┌────────────────────────────────────────────────────────────────────┐   │
│  │                    ZERO TRUST GATEWAY                              │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐            │   │
│  │  │ OAuth2/OIDC  │  │   mTLS       │  │  API Gateway │            │   │
│  │  │ Auth         │  │   Verify     │  │  (Rate Limit)│            │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘            │   │
│  └────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│                            (Authenticated)                                  │
│                                    ▼                                        │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
┌─────────────────────────────────────────────────────────────────────────────┐
│                        PRESENTATION LAYER (ENCRYPTED)                       │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │              Web Dashboard (React) - HTTPS Only                      │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐   │  │
│  │  │ Encrypted  │  │  Encrypted │  │ Blockchain │  │ Secure AI  │   │  │
│  │  │ Live Feeds │  │  Alerts    │  │ Audit Log  │  │ Chat (E2E) │   │  │
│  │  │ (WSS)      │  │            │  │  Viewer    │  │            │   │  │
│  │  └────────────┘  └────────────┘  └────────────┘  └────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                         WebSocket Secure (WSS) + TLS 1.3
                         REST API (HTTPS) + JWT Tokens
                                     │
┌─────────────────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER (SECURED)                              │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    FastAPI Backend (Hardened)                        │  │
│  │                                                                      │  │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐    │  │
│  │  │ WSS Manager     │  │ Encrypted API   │  │ Security        │    │  │
│  │  │ + AES-256-GCM   │  │ + JWT Auth      │  │ Middleware      │    │  │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘    │  │
│  │                                                                      │  │
│  │  ┌─────────────────────────────────────────────────────────────┐   │  │
│  │  │              Cryptographic Service Layer                    │   │  │
│  │  │  • Key Management (Vault)                                  │   │  │
│  │  │  • Encryption/Decryption (AES-256-GCM)                     │   │  │
│  │  │  • Digital Signatures (ECDSA)                              │   │  │
│  │  │  • Hash Generation (SHA-256)                               │   │  │
│  │  └─────────────────────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                    ┌────────────────┼────────────────┐
                    │                │                │
                    ▼                ▼                ▼
┌──────────────────────────┐  ┌───────────────┐  ┌────────────────────────┐
│   AI/ML LAYER            │  │  BLOCKCHAIN   │  │   ENCRYPTED DATA       │
│   (SECURED)              │  │  LAYER        │  │   LAYER                │
│                          │  │               │  │                        │
│ ┌──────────────────────┐ │  │ ┌───────────┐ │  │ ┌────────────────────┐│
│ │ Encrypted Video      │ │  │ │ Ethereum  │ │  │ │   OpenSearch       ││
│ │ Processing           │ │  │ │ Polygon   │ │  │ │   (Encrypted)      ││
│ │ • DTLS-SRTP Decrypt  │ │  │ │ (L2)      │ │  │ │                    ││
│ │ • Frame validation   │ │  │ └─────┬─────┘ │  │ │ • Encryption at    ││
│ └──────────────────────┘ │  │       │       │  │ │   rest (AES-256)   ││
│                          │  │       ▼       │  │ │ • Field-level      ││
│ ┌──────────────────────┐ │  │ ┌───────────┐ │  │ │   encryption       ││
│ │ YOLO Detection       │ │  │ │   Smart   │ │  │ │ • Access logs      ││
│ │ • Adversarial defense│ │  │ │ Contracts │ │  │ └────────────────────┘│
│ │ • Input sanitization │ │  │ │           │ │  │                        │
│ │ • Confidence checks  │ │  │ │• LogHash  │ │  │ ┌────────────────────┐│
│ └──────────────────────┘ │  │ │• Audit    │ │  │ │   Vector DB        ││
│                          │  │ │• Verify   │ │  │ │   (Encrypted)      ││
│ ┌──────────────────────┐ │  │ └─────┬─────┘ │  │ │                    ││
│ │ Cryptographic Logger │ │  │       │       │  │ │ • Encrypted vectors││
│ │ • SHA-256 hashing    │◄─┼──┼───────┘       │  │ │ • Secure search    ││
│ │ • Digital signatures │  │  │               │  │ └────────────────────┘│
│ │ • Merkle tree        │  │  │ ┌───────────┐ │  │                        │
│ └──────────────────────┘ │  │ │   IPFS    │ │  │ ┌────────────────────┐│
│                          │  │ │ (Video    │ │  │ │   Key Vault        ││
│ ┌──────────────────────┐ │  │ │  Archive) │ │  │ │   (HashiCorp)      ││
│ │ Secure LLM Service   │ │  │ └───────────┘ │  │ │                    ││
│ │ • Prompt sanitization│ │  │               │  │ │ • Master keys      ││
│ │ • Response validation│ │  │               │  │ │ • Rotation policy  ││
│ │ • Rate limiting      │ │  │               │  │ │ • Audit trails     ││
│ └──────────────────────┘ │  │               │  │ └────────────────────┘│
└──────────────────────────┘  └───────────────┘  └────────────────────────┘
                                                            │
┌─────────────────────────────────────────────────────────────────────────────┐
│                     ENCRYPTED INPUT LAYER                                   │
│                                                                             │
│  📱 Phone Camera 1          📱 Phone Camera 2         📱 Phone Camera 3    │
│  (TLS 1.3 / DTLS)           (TLS 1.3 / DTLS)         (TLS 1.3 / DTLS)    │
│         │                           │                          │           │
│         └───────────────────────────┴──────────────────────────┘           │
│                   Encrypted Streams (AES-256-GCM)                          │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Component Architecture with Security Layers

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    ADVANCED BACKEND ARCHITECTURE                        │
│                                                                         │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                    FastAPI Application                         │   │
│  │                                                                │   │
│  │  main.py (Security Hardened)                                   │   │
│  │  ├── Security Middleware                                       │   │
│  │  │   ├── CORS (Strict)                                        │   │
│  │  │   ├── Rate Limiting (per IP/token)                         │   │
│  │  │   ├── Input Validation (Pydantic + Custom)                 │   │
│  │  │   ├── XSS Protection                                       │   │
│  │  │   └── CSRF Protection                                      │   │
│  │  │                                                             │   │
│  │  ├── Authentication & Authorization                            │   │
│  │  │   ├── OAuth2 / OIDC Integration                            │   │
│  │  │   ├── JWT Token Management                                 │   │
│  │  │   ├── Role-Based Access Control (RBAC)                     │   │
│  │  │   └── API Key Management                                   │   │
│  │  │                                                             │   │
│  │  ├── /api/v1/ (All endpoints require JWT)                     │   │
│  │  │   ├── cameras/        (RBAC: admin, operator)              │   │
│  │  │   ├── detections/     (RBAC: viewer, operator, admin)      │   │
│  │  │   ├── alerts/         (RBAC: all authenticated)            │   │
│  │  │   ├── blockchain/     (RBAC: auditor, admin)               │   │
│  │  │   ├── chat/           (RBAC: all authenticated)            │   │
│  │  │   └── audit/          (RBAC: auditor only)                 │   │
│  │  │                                                             │   │
│  │  ├── /ws/ (WebSocket Secure)                                  │   │
│  │  │   ├── /stream         (Encrypted with AES-256-GCM)         │   │
│  │  │   ├── /detections     (End-to-end encrypted)               │   │
│  │  │   └── /alerts         (Encrypted + signed)                 │   │
│  │  │                                                             │   │
│  │  └── /blockchain/                                              │   │
│  │      ├── /verify          (Verify log integrity)              │   │
│  │      ├── /audit           (Get audit trail)                   │   │
│  │      └── /proof           (Generate cryptographic proof)      │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                   Security Services                            │   │
│  │                                                                │   │
│  │  encryption_service.py                                         │   │
│  │  ├── StreamEncryption                                          │   │
│  │  │   ├── encrypt_frame(frame) → encrypted_data                │   │
│  │  │   ├── decrypt_frame(encrypted) → frame                     │   │
│  │  │   └── rotate_keys()                                        │   │
│  │  │                                                             │   │
│  │  ├── DataEncryption                                            │   │
│  │  │   ├── encrypt_at_rest(data) → ciphertext                   │   │
│  │  │   ├── decrypt_at_rest(ciphertext) → data                   │   │
│  │  │   └── field_level_encrypt(field) → encrypted               │   │
│  │  │                                                             │   │
│  │  └── KeyManagement                                             │   │
│  │      ├── generate_key()                                        │   │
│  │      ├── store_key_vault()                                     │   │
│  │      ├── retrieve_key()                                        │   │
│  │      └── rotate_keys_schedule()                               │   │
│  │                                                                │   │
│  │  hash_service.py                                               │   │
│  │  ├── SHA256Hasher                                              │   │
│  │  │   ├── hash_log(log) → digest                               │   │
│  │  │   ├── verify_integrity(log, hash) → bool                   │   │
│  │  │   └── merkle_root(logs[]) → root_hash                      │   │
│  │  │                                                             │   │
│  │  └── DigitalSignature                                          │   │
│  │      ├── sign_data(data, private_key) → signature             │   │
│  │      └── verify_signature(data, sig, public_key) → bool       │   │
│  │                                                                │   │
│  │  blockchain_service.py                                         │   │
│  │  ├── BlockchainClient                                          │   │
│  │  │   ├── connect_network(provider_url)                        │   │
│  │  │   ├── deploy_contract()                                    │   │
│  │  │   └── get_wallet()                                         │   │
│  │  │                                                             │   │
│  │  ├── LogStorage                                                │   │
│  │  │   ├── store_hash_on_chain(log_id, hash)                    │   │
│  │  │   ├── batch_store_hashes(hashes[])                         │   │
│  │  │   └── get_hash_from_chain(log_id) → hash                   │   │
│  │  │                                                             │   │
│  │  └── SmartContractManager                                      │   │
│  │      ├── verify_log_integrity(log_id)                         │   │
│  │      ├── audit_trail(start, end) → events[]                   │   │
│  │      └── emit_alert_event(alert)                              │   │
│  │                                                                │   │
│  │  ipfs_service.py                                               │   │
│  │  ├── IPFSClient                                                │   │
│  │  │   ├── upload_video(video_file) → ipfs_hash                 │   │
│  │  │   ├── retrieve_video(ipfs_hash) → video_file               │   │
│  │  │   └── pin_content(ipfs_hash)                               │   │
│  │  │                                                             │   │
│  │  └── VideoArchiver                                             │   │
│  │      ├── archive_frame_batch(frames[])                        │   │
│  │      └── get_archived_frames(log_id) → frames[]               │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │                 Enhanced AI Services                           │   │
│  │                                                                │   │
│  │  secure_detection_engine.py                                    │   │
│  │  ├── AdversarialDefense                                        │   │
│  │  │   ├── detect_adversarial_input(frame) → bool               │   │
│  │  │   ├── sanitize_frame(frame) → clean_frame                  │   │
│  │  │   └── confidence_calibration(detections)                   │   │
│  │  │                                                             │   │
│  │  ├── SecureYOLODetector                                        │   │
│  │  │   ├── validate_input(frame) → bool                         │   │
│  │  │   ├── detect_with_verification(frame)                      │   │
│  │  │   └── generate_detection_proof(detections)                 │   │
│  │  │                                                             │   │
│  │  └── ExplainableAI                                             │   │
│  │      ├── generate_explanation(detection)                      │   │
│  │      ├── confidence_breakdown(detection)                      │   │
│  │      └── visual_attention_map(frame) → heatmap                │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │        🌟 Real-Time Conversational AI Service                  │   │
│  │                                                                │   │
│  │  conversational_ai.py                                          │   │
│  │  ├── ConversationManager                                       │   │
│  │  │   ├── create_session(user_id)                              │   │
│  │  │   ├── process_message(session_id, message)                 │   │
│  │  │   ├── classify_intent(message, history)                    │   │
│  │  │   ├── get_live_data(intent)                                │   │
│  │  │   ├── get_historical_data(intent)                          │   │
│  │  │   └── generate_response(context, message)                  │   │
│  │  │                                                             │   │
│  │  ├── RealtimeConversationStreamer                             │   │
│  │  │   ├── start_live_monitoring(session_id)                    │   │
│  │  │   ├── stream_updates(detection)                            │   │
│  │  │   └── is_relevant(detection, context)                      │   │
│  │  │                                                             │   │
│  │  ├── ProactiveInsights                                         │   │
│  │  │   ├── suggest_insights(session)                            │   │
│  │  │   ├── analyze_patterns()                                   │   │
│  │  │   └── predict_future_events()                              │   │
│  │  │                                                             │   │
│  │  └── SecureConversationEncryption                             │   │
│  │      ├── encrypt_message(message, session_key)                │   │
│  │      ├── decrypt_message(ciphertext, session_key)             │   │
│  │      └── end_to_end_encryption()                              │   │
│  │                                                                │   │
│  │  Features:                                                     │   │
│  │  • Multi-turn dialogue with context                           │   │
│  │  • Live data streaming integration                            │   │
│  │  • Intent classification (live/historical/analysis)           │   │
│  │  • Proactive insights and suggestions                         │   │
│  │  • Encrypted conversation channels                            │   │
│  │  • Session management with RBAC                               │   │
│  └────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Security Layer Architecture

### Defense in Depth Model

```
┌─────────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                              │
│                                                                 │
│  Layer 1: Perimeter Security                                    │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • Firewall (only 443, 8000 open)                          │ │
│  │ • DDoS Protection (Cloudflare/AWS Shield)                 │ │
│  │ • IP Whitelisting (camera sources)                        │ │
│  │ • Geographic restrictions                                 │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 2: Authentication                                        │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • OAuth2 / OpenID Connect                                 │ │
│  │ • Multi-Factor Authentication (MFA)                       │ │
│  │ • Certificate-based auth (mTLS)                           │ │
│  │ • JWT with short expiry (15 min)                          │ │
│  │ • Refresh token rotation                                  │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 3: Authorization                                         │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • Role-Based Access Control (RBAC)                        │ │
│  │   - Admin: Full access                                    │ │
│  │   - Operator: View + control cameras                      │ │
│  │   - Viewer: View only                                     │ │
│  │   - Auditor: Blockchain audit access                      │ │
│  │ • Attribute-Based Access Control (ABAC)                   │ │
│  │ • Least privilege principle                               │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 4: Transport Encryption                                  │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • TLS 1.3 (all HTTP traffic)                              │ │
│  │ • DTLS-SRTP (video streams)                               │ │
│  │ • Perfect Forward Secrecy (PFS)                           │ │
│  │ • Certificate pinning (mobile apps)                       │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 5: Data Encryption                                       │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • Encryption at rest (AES-256-GCM)                        │ │
│  │ • Encryption in transit (TLS 1.3)                         │ │
│  │ • Field-level encryption (sensitive data)                 │ │
│  │ • End-to-end encryption (chat)                            │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 6: Integrity & Audit                                     │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • SHA-256 hashing (all logs)                              │ │
│  │ • Digital signatures (ECDSA)                              │ │
│  │ • Blockchain storage (immutable)                          │ │
│  │ • Tamper detection (hash verification)                    │ │
│  │ • Audit logs (all access)                                 │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 7: Application Security                                  │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • Input validation (all endpoints)                        │ │
│  │ • Output encoding (prevent XSS)                           │ │
│  │ • SQL injection prevention (ORM)                          │ │
│  │ • Command injection prevention                            │ │
│  │ • CSRF protection                                         │ │
│  │ • Rate limiting (prevent abuse)                           │ │
│  └───────────────────────────────────────────────────────────┘ │
│                          ▼                                      │
│  Layer 8: Monitoring & Response                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ • Real-time threat detection                              │ │
│  │ • Anomaly detection (ML-based)                            │ │
│  │ • Security event logging (SIEM)                           │ │
│  │ • Automated incident response                             │ │
│  │ • Forensic analysis                                       │ │
│  └───────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## Blockchain Integration

### Blockchain Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    BLOCKCHAIN LAYER                             │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              Smart Contract (Solidity)                    │ │
│  │                                                           │ │
│  │  contract DetectionAudit {                                │ │
│  │                                                           │ │
│  │    struct LogEntry {                                      │ │
│  │      string logId;                                        │ │
│  │      bytes32 hash;          // SHA-256 of detection log   │ │
│  │      uint256 timestamp;                                   │ │
│  │      address recorder;      // Who stored it              │ │
│  │      string cameraId;                                     │ │
│  │    }                                                      │ │
│  │                                                           │ │
│  │    mapping(string => LogEntry) public logs;               │ │
│  │    mapping(uint256 => string[]) public dailyLogs;         │ │
│  │                                                           │ │
│  │    event LogStored(                                       │ │
│  │      string logId,                                        │ │
│  │      bytes32 hash,                                        │ │
│  │      uint256 timestamp                                    │ │
│  │    );                                                     │ │
│  │                                                           │ │
│  │    function storeLog(                                     │ │
│  │      string memory _logId,                                │ │
│  │      bytes32 _hash,                                       │ │
│  │      string memory _cameraId                              │ │
│  │    ) public {                                             │ │
│  │      require(logs[_logId].timestamp == 0, "Exists");      │ │
│  │                                                           │ │
│  │      logs[_logId] = LogEntry({                            │ │
│  │        logId: _logId,                                     │ │
│  │        hash: _hash,                                       │ │
│  │        timestamp: block.timestamp,                        │ │
│  │        recorder: msg.sender,                              │ │
│  │        cameraId: _cameraId                                │ │
│  │      });                                                  │ │
│  │                                                           │ │
│  │      uint256 day = block.timestamp / 86400;               │ │
│  │      dailyLogs[day].push(_logId);                         │ │
│  │                                                           │ │
│  │      emit LogStored(_logId, _hash, block.timestamp);      │ │
│  │    }                                                      │ │
│  │                                                           │ │
│  │    function verifyLog(                                    │ │
│  │      string memory _logId,                                │ │
│  │      bytes32 _hash                                        │ │
│  │    ) public view returns (bool) {                         │ │
│  │      return logs[_logId].hash == _hash;                   │ │
│  │    }                                                      │ │
│  │                                                           │ │
│  │    function batchStoreLogs(                               │ │
│  │      string[] memory _logIds,                             │ │
│  │      bytes32[] memory _hashes,                            │ │
│  │      string memory _cameraId                              │ │
│  │    ) public {                                             │ │
│  │      for(uint i = 0; i < _logIds.length; i++) {           │ │
│  │        storeLog(_logIds[i], _hashes[i], _cameraId);       │ │
│  │      }                                                    │ │
│  │    }                                                      │ │
│  │  }                                                        │ │
│  └───────────────────────────────────────────────────────────┘ │
│                                                                 │
│  Network: Polygon (L2) - Low gas fees                           │
│  Fallback: Ethereum mainnet (critical logs)                     │
│  Alternative: Private blockchain (Hyperledger)                  │
└─────────────────────────────────────────────────────────────────┘

DATA FLOW TO BLOCKCHAIN
═══════════════════════

Detection Generated
      │
      ▼
┌─────────────────────┐
│ Generate SHA-256    │
│ hash of log         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Batch accumulator   │
│ (collect 10 logs)   │
└──────────┬──────────┘
           │
           │ Every 10 logs or 5 minutes
           ▼
┌─────────────────────┐
│ Merkle Tree         │
│ • Create tree       │
│ • Get root hash     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Store on Blockchain │
│ • Transaction       │
│ • Gas estimation    │
│ • Error handling    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Wait confirmation   │
│ (2-3 blocks)        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Update DB with      │
│ • Transaction hash  │
│ • Block number      │
│ • Confirmation      │
└─────────────────────┘

VERIFICATION FLOW
════════════════

User requests verification of log_id
      │
      ▼
┌─────────────────────┐
│ Retrieve log from   │
│ OpenSearch          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Recompute SHA-256   │
│ hash of log         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Query blockchain    │
│ for stored hash     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Compare hashes      │
│ computed vs stored  │
└──────────┬──────────┘
           │
           ├──(Match)────► ✅ Log is authentic
           │
           └─(No Match)──► ❌ Log has been tampered
```

### Blockchain Implementation

**Python Blockchain Client:**
```python
from web3 import Web3
from eth_account import Account
import json
import hashlib

class BlockchainService:
    def __init__(self, provider_url, private_key, contract_address):
        self.w3 = Web3(Web3.HTTPProvider(provider_url))
        self.account = Account.from_key(private_key)
        self.contract = self._load_contract(contract_address)
        self.batch = []
        self.BATCH_SIZE = 10

    def _load_contract(self, address):
        """Load smart contract"""
        with open('DetectionAudit.json', 'r') as f:
            contract_json = json.load(f)

        contract = self.w3.eth.contract(
            address=address,
            abi=contract_json['abi']
        )
        return contract

    def hash_log(self, log):
        """Generate SHA-256 hash of detection log"""
        # Create canonical representation
        log_str = json.dumps(log, sort_keys=True)
        hash_bytes = hashlib.sha256(log_str.encode()).digest()
        return '0x' + hash_bytes.hex()

    def store_log_hash(self, log_id, log_data, camera_id):
        """Store individual log hash on blockchain"""
        log_hash = self.hash_log(log_data)

        # Build transaction
        txn = self.contract.functions.storeLog(
            log_id,
            bytes.fromhex(log_hash[2:]),  # Remove 0x prefix
            camera_id
        ).build_transaction({
            'from': self.account.address,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'gas': 200000,
            'gasPrice': self.w3.eth.gas_price
        })

        # Sign and send
        signed_txn = self.account.sign_transaction(txn)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)

        # Wait for confirmation
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)

        return {
            'transaction_hash': tx_hash.hex(),
            'block_number': receipt['blockNumber'],
            'gas_used': receipt['gasUsed'],
            'log_hash': log_hash
        }

    def add_to_batch(self, log_id, log_data, camera_id):
        """Add log to batch for efficient storage"""
        log_hash = self.hash_log(log_data)
        self.batch.append({
            'log_id': log_id,
            'hash': log_hash,
            'camera_id': camera_id
        })

        # Store when batch is full
        if len(self.batch) >= self.BATCH_SIZE:
            return self.store_batch()

        return None

    def store_batch(self):
        """Store batch of logs on blockchain"""
        if not self.batch:
            return None

        log_ids = [item['log_id'] for item in self.batch]
        hashes = [bytes.fromhex(item['hash'][2:]) for item in self.batch]
        camera_id = self.batch[0]['camera_id']

        # Build transaction
        txn = self.contract.functions.batchStoreLogs(
            log_ids,
            hashes,
            camera_id
        ).build_transaction({
            'from': self.account.address,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'gas': 500000 + (len(self.batch) * 50000),  # Dynamic gas
            'gasPrice': self.w3.eth.gas_price
        })

        # Sign and send
        signed_txn = self.account.sign_transaction(txn)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)

        # Wait for confirmation
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)

        result = {
            'transaction_hash': tx_hash.hex(),
            'block_number': receipt['blockNumber'],
            'gas_used': receipt['gasUsed'],
            'logs_stored': len(self.batch)
        }

        # Clear batch
        self.batch = []

        return result

    def verify_log_integrity(self, log_id, log_data):
        """Verify log hasn't been tampered with"""
        # Compute current hash
        computed_hash = self.hash_log(log_data)

        # Get stored hash from blockchain
        stored_entry = self.contract.functions.logs(log_id).call()

        if stored_entry[1] == 0:  # timestamp == 0 means not found
            return {
                'verified': False,
                'reason': 'Log not found on blockchain'
            }

        stored_hash = '0x' + stored_entry[1].hex()  # stored_entry[1] is hash

        # Compare
        if computed_hash == stored_hash:
            return {
                'verified': True,
                'stored_at': stored_entry[2],  # timestamp
                'recorder': stored_entry[3],    # address
                'camera_id': stored_entry[4]    # camera_id
            }
        else:
            return {
                'verified': False,
                'reason': 'Hash mismatch - log has been modified',
                'computed_hash': computed_hash,
                'stored_hash': stored_hash
            }

    def get_audit_trail(self, start_date, end_date):
        """Get all logs stored in date range"""
        start_day = start_date // 86400
        end_day = end_date // 86400

        all_logs = []
        for day in range(start_day, end_day + 1):
            daily_logs = self.contract.functions.dailyLogs(day).call()
            all_logs.extend(daily_logs)

        return all_logs
```

---

## Encrypted Video Streaming

### TLS 1.3 Implementation

**Architecture:**
```
┌─────────────────────────────────────────────────────────────┐
│              TLS 1.3 HANDSHAKE FLOW                         │
│                                                             │
│  Phone Camera                          Backend Server      │
│       │                                      │              │
│       │  ─────── ClientHello ─────────────► │              │
│       │  (Supported ciphers, extensions)    │              │
│       │                                      │              │
│       │  ◄──── ServerHello + Certificate ── │              │
│       │  (Chosen cipher: TLS_AES_256_GCM)   │              │
│       │  (Server certificate + public key)  │              │
│       │                                      │              │
│       │  [Client verifies certificate]      │              │
│       │  [ECDHE key exchange]               │              │
│       │                                      │              │
│       │  ─── Encrypted Handshake Finish ──► │              │
│       │                                      │              │
│       │  ◄─── Encrypted Handshake Finish ── │              │
│       │                                      │              │
│       │  ═════════════════════════════════  │              │
│       │     ENCRYPTED CONNECTION READY      │              │
│       │  ═════════════════════════════════  │              │
│       │                                      │              │
│       │  ─── Application Data (Encrypted) ─► │              │
│       │      [Video frames]                  │              │
│       │                                      │              │
│       │  ◄── Application Data (Encrypted) ── │              │
│       │      [Acknowledgments]               │              │
│       │                                      │              │
└─────────────────────────────────────────────────────────────┘

ENCRYPTION DETAILS
─────────────────
Cipher Suite: TLS_AES_256_GCM_SHA384
- Encryption: AES-256 in GCM mode
- Authentication: AEAD (Authenticated Encryption with Associated Data)
- Key Exchange: ECDHE (Elliptic Curve Diffie-Hellman Ephemeral)
- Hash: SHA-384

Key Properties:
- Perfect Forward Secrecy (PFS): Old sessions can't be decrypted
- Zero-RTT: Faster subsequent connections
- Stronger security: Removed weak ciphers
```

**Backend TLS Configuration:**
```python
import ssl
from fastapi import FastAPI
import uvicorn

app = FastAPI()

# Configure TLS/SSL
ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
ssl_context.load_cert_chain(
    certfile='/path/to/fullchain.pem',
    keyfile='/path/to/privkey.pem'
)

# Force TLS 1.3 only
ssl_context.minimum_version = ssl.TLSVersion.TLSv1_3

# Strong cipher suites only
ssl_context.set_ciphers('TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256')

# Disable compression (CRIME attack prevention)
ssl_context.options |= ssl.OP_NO_COMPRESSION

# Run with SSL
if __name__ == '__main__':
    uvicorn.run(
        app,
        host='0.0.0.0',
        port=8443,
        ssl_certfile='/path/to/fullchain.pem',
        ssl_keyfile='/path/to/privkey.pem',
        ssl_version=ssl.PROTOCOL_TLS_SERVER,
        ssl_cert_reqs=ssl.CERT_NONE  # or CERT_REQUIRED for mTLS
    )
```

### WebRTC with DTLS-SRTP

**For Low-Latency Encrypted Streaming:**

```
┌─────────────────────────────────────────────────────────────┐
│           WebRTC ENCRYPTED STREAM FLOW                      │
│                                                             │
│  Phone (Browser)                    Backend (aiortc)       │
│       │                                      │              │
│       │  ───────── SDP Offer ─────────────► │              │
│       │  {                                   │              │
│       │    video: true,                      │              │
│       │    audio: false,                     │              │
│       │    iceServers: [...]                 │              │
│       │  }                                   │              │
│       │                                      │              │
│       │  ◄──────── SDP Answer ────────────── │              │
│       │  {                                   │              │
│       │    accepted codecs,                  │              │
│       │    DTLS fingerprint,                 │              │
│       │    ICE candidates                    │              │
│       │  }                                   │              │
│       │                                      │              │
│       │  ═══════ DTLS Handshake ═══════════ │              │
│       │  (Establish encryption keys)         │              │
│       │                                      │              │
│       │  ═══════ SRTP Stream ══════════════► │              │
│       │  [Encrypted video packets]           │              │
│       │  Each packet:                        │              │
│       │  • RTP header (unencrypted)          │              │
│       │  • Payload (AES-128 encrypted)       │              │
│       │  • Auth tag (HMAC-SHA1)              │              │
│       │                                      │              │
│       │                  [Decryption] ───────┤              │
│       │                  [YOLO Detection]    │              │
│       │                                      │              │
└─────────────────────────────────────────────────────────────┘
```

**Implementation:**

**Phone-Side (JavaScript):**
```javascript
// Phone browser streaming with WebRTC
const pc = new RTCPeerConnection({
  iceServers: [
    { urls: 'stun:stun.l.google.com:19302' }
  ]
});

// Get camera stream
const stream = await navigator.mediaDevices.getUserMedia({
  video: {
    width: { ideal: 1280 },
    height: { ideal: 720 },
    frameRate: { ideal: 15 }
  }
});

// Add to peer connection (encryption automatic)
stream.getTracks().forEach(track => {
  pc.addTrack(track, stream);
});

// Create offer
const offer = await pc.createOffer();
await pc.setLocalDescription(offer);

// Send offer to server
const response = await fetch('https://backend/api/v1/webrtc/offer', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ sdp: offer })
});

const answer = await response.json();
await pc.setRemoteDescription(new RTCSessionDescription(answer));

// Stream is now encrypted with DTLS-SRTP!
console.log('Encrypted stream established');
```

**Backend (Python with aiortc):**
```python
from aiortc import RTCPeerConnection, RTCSessionDescription, VideoStreamTrack
from aiortc.contrib.media import MediaRecorder
import asyncio

class DetectionVideoTrack(VideoStreamTrack):
    def __init__(self, track, detector):
        super().__init__()
        self.track = track
        self.detector = detector

    async def recv(self):
        """Receive and process encrypted frame"""
        # Frame is automatically decrypted by aiortc
        frame = await self.track.recv()

        # Convert to numpy for detection
        img = frame.to_ndarray(format="bgr24")

        # Run YOLO detection
        detections = self.detector.detect(img)

        # Store with hash
        log = {
            'frame_id': str(uuid.uuid4()),
            'timestamp': int(time.time() * 1000),
            'detections': detections
        }

        # Hash and store on blockchain
        log_hash = hash_service.hash_log(log)
        blockchain_service.add_to_batch(log['frame_id'], log, 'webrtc_camera')

        # Save to DB
        await db.save_detection_log(log)

        return frame

async def webrtc_offer(request):
    """Handle WebRTC offer from phone"""
    params = await request.json()

    # Create peer connection
    pc = RTCPeerConnection()

    @pc.on("track")
    async def on_track(track):
        if track.kind == "video":
            # Wrap track with detection
            detection_track = DetectionVideoTrack(track, yolo_detector)

            # Optionally record
            recorder = MediaRecorder("output.mp4")
            recorder.addTrack(detection_track)
            await recorder.start()

    # Set remote description (offer)
    offer = RTCSessionDescription(
        sdp=params["sdp"],
        type="offer"
    )
    await pc.setRemoteDescription(offer)

    # Create answer
    answer = await pc.createAnswer()
    await pc.setLocalDescription(answer)

    # Return answer (client will establish encrypted connection)
    return {
        "sdp": pc.localDescription.sdp,
        "type": pc.localDescription.type
    }
```

### Frame-Level Encryption (Custom)

**For Additional Security Layer:**

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
import os

class FrameEncryption:
    def __init__(self, key_manager):
        self.key_manager = key_manager
        self.backend = default_backend()

    def encrypt_frame(self, frame_bytes, camera_id):
        """Encrypt video frame with AES-256-GCM"""
        # Get or generate key for camera
        key = self.key_manager.get_camera_key(camera_id)

        # Generate random nonce (96 bits for GCM)
        nonce = os.urandom(12)

        # Create cipher
        cipher = Cipher(
            algorithms.AES(key),
            modes.GCM(nonce),
            backend=self.backend
        )

        encryptor = cipher.encryptor()

        # Associated data (authenticated but not encrypted)
        associated_data = f"{camera_id}:{int(time.time())}".encode()
        encryptor.authenticate_additional_data(associated_data)

        # Encrypt
        ciphertext = encryptor.update(frame_bytes) + encryptor.finalize()

        # Get authentication tag
        tag = encryptor.tag

        # Return: nonce + tag + ciphertext
        return nonce + tag + ciphertext

    def decrypt_frame(self, encrypted_data, camera_id):
        """Decrypt video frame"""
        # Extract components
        nonce = encrypted_data[:12]
        tag = encrypted_data[12:28]  # 16 bytes for GCM tag
        ciphertext = encrypted_data[28:]

        # Get key
        key = self.key_manager.get_camera_key(camera_id)

        # Create cipher
        cipher = Cipher(
            algorithms.AES(key),
            modes.GCM(nonce, tag),
            backend=self.backend
        )

        decryptor = cipher.decryptor()

        # Associated data (must match encryption)
        associated_data = f"{camera_id}:{int(time.time())}".encode()
        decryptor.authenticate_additional_data(associated_data)

        # Decrypt
        try:
            plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            return plaintext
        except Exception as e:
            # Authentication failed - data tampered
            raise ValueError("Frame authentication failed - tampering detected")

class KeyManager:
    def __init__(self, vault_client):
        self.vault = vault_client
        self.key_cache = {}
        self.KEY_ROTATION_INTERVAL = 86400  # 24 hours

    def get_camera_key(self, camera_id):
        """Get encryption key for camera"""
        # Check cache
        if camera_id in self.key_cache:
            key_data = self.key_cache[camera_id]
            # Check if key needs rotation
            if time.time() - key_data['created_at'] < self.KEY_ROTATION_INTERVAL:
                return key_data['key']

        # Generate new key or retrieve from vault
        key = self.vault.get_secret(f"camera_keys/{camera_id}")

        if not key:
            # Generate new 256-bit key
            key = os.urandom(32)
            self.vault.store_secret(f"camera_keys/{camera_id}", key)

        # Cache
        self.key_cache[camera_id] = {
            'key': key,
            'created_at': time.time()
        }

        return key

    def rotate_key(self, camera_id):
        """Rotate encryption key for camera"""
        new_key = os.urandom(32)
        self.vault.store_secret(
            f"camera_keys/{camera_id}",
            new_key,
            metadata={'rotated_at': time.time()}
        )

        # Update cache
        self.key_cache[camera_id] = {
            'key': new_key,
            'created_at': time.time()
        }

        return new_key
```

---

## Advanced Data Flow

### Secure End-to-End Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│            ENCRYPTED DATA FLOW (END-TO-END)                     │
└─────────────────────────────────────────────────────────────────┘

PHASE 1: ENCRYPTED INGESTION
════════════════════════════
📱 Phone Camera
      │
      │ [TLS 1.3 Handshake]
      │ • Establish secure channel
      │ • Exchange keys (ECDHE)
      ▼
┌─────────────────────┐
│ TLS 1.3 Tunnel      │  ← All data encrypted in transit
│ (AES-256-GCM)       │
└──────────┬──────────┘
           │
           │ [Encrypted Video Stream]
           ▼
┌─────────────────────┐
│ SSL Termination     │  ← Decrypt for processing
│ (Backend)           │
└──────────┬──────────┘
           │
           │ [Plaintext Frame]
           ▼

PHASE 2: SECURE PROCESSING
═════════════════════════
┌─────────────────────┐
│ Input Validation    │  ← Check for adversarial inputs
│ • Size limits       │
│ • Format check      │
│ • Magic byte verify │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ YOLO Detection      │  ← Process in secure enclave
│ (Sandboxed)         │
└──────────┬──────────┘
           │
           │ [Detection Results]
           ▼
┌─────────────────────┐
│ Hash Generation     │  ← SHA-256(detection_log)
│ SHA-256             │     → 32-byte digest
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Digital Signature   │  ← ECDSA(hash, private_key)
│ ECDSA               │     → Signature
└──────────┬──────────┘
           │
           ├────────────────────┬────────────────┐
           │                    │                │
           ▼                    ▼                ▼

PHASE 3: SECURE STORAGE
═══════════════════════
┌──────────────┐  ┌───────────────┐  ┌─────────────────┐
│ OpenSearch   │  │  Blockchain   │  │   Vector DB     │
│ (Encrypted)  │  │  (Immutable)  │  │   (Encrypted)   │
│              │  │               │  │                 │
│ • Encrypt    │  │ • Store hash  │  │ • Encrypt vec   │
│   at rest    │  │ • Tx hash     │  │   embeddings    │
│ • Store:     │  │ • Block num   │  │ • Store for RAG │
│   - Log      │  │ • Timestamp   │  │                 │
│   - Hash     │  │               │  │                 │
│   - Signature│  │               │  │                 │
│   - Tx hash  │  │               │  │                 │
└──────────────┘  └───────────────┘  └─────────────────┘
       │                  │                    │
       └──────────────────┴────────────────────┘
                          │

PHASE 4: ENCRYPTED DELIVERY
═══════════════════════════
                          ▼
          ┌────────────────────────────┐
          │  WebSocket Secure (WSS)    │
          │  • TLS 1.3 encryption      │
          │  • Per-message payload     │
          │    encryption (optional)   │
          └──────────────┬─────────────┘
                         │
                         │ [Encrypted JSON]
                         │ {
                         │   frame: "base64...",
                         │   detections: [...],
                         │   signature: "...",
                         │   blockchain_tx: "0x..."
                         │ }
                         ▼
          ┌────────────────────────────┐
          │  Browser Client (HTTPS)    │
          │  • Verify signature        │
          │  • Render detections       │
          │  • Show blockchain proof   │
          └────────────────────────────┘

PHASE 5: VERIFICATION FLOW
═════════════════════════
User clicks "Verify Log Integrity"
                │
                ▼
        ┌───────────────────┐
        │ Fetch log from DB │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │ Recompute hash    │
        │ SHA-256(log)      │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │ Query blockchain  │
        │ Get stored hash   │
        └─────────┬─────────┘
                  │
                  ▼
        ┌───────────────────┐
        │ Compare hashes    │
        └─────────┬─────────┘
                  │
          ┌───────┴───────┐
          │               │
    [Match]           [Mismatch]
          │               │
          ▼               ▼
    ✅ Verified     ❌ Tampered!
```

---

## Technology Stack (Advanced)

### Complete Advanced Stack

```
┌─────────────────────────────────────────────────────────────┐
│              ADVANCED TECHNOLOGY STACK                      │
└─────────────────────────────────────────────────────────────┘

SECURITY & ENCRYPTION
────────────────────
TLS/SSL:          OpenSSL 3.0
                  • TLS 1.3 only
                  • Strong cipher suites
                  • Certificate management

Encryption Lib:   cryptography (Python)
                  • AES-256-GCM
                  • ECDSA (P-256, P-384)
                  • SHA-256, SHA-384
                  • HKDF, PBKDF2

Key Management:   HashiCorp Vault
                  • Secret storage
                  • Dynamic secrets
                  • Key rotation
                  • Audit logging

Alternative:      AWS KMS / Azure Key Vault
                  • Cloud-based HSM
                  • Managed keys

Certificate:      Let's Encrypt (Free CA)
                  • Auto-renewal
                  • ACME protocol

mTLS:             Client certificates
                  • Camera authentication
                  • Service-to-service auth


BLOCKCHAIN STACK
───────────────
Smart Contracts:  Solidity 0.8+
                  • Detection audit contract
                  • Access control
                  • Event logging

Network:          Polygon (Recommended)
                  • Layer 2 Ethereum
                  • Low gas fees (~$0.001/tx)
                  • Fast confirmations (2s)
                  • EVM compatible

Alternative:      Ethereum Mainnet
                  • High security
                  • Higher fees (~$1-10/tx)
                  • Use for critical logs

Private Option:   Hyperledger Fabric
                  • Permissioned blockchain
                  • No gas fees
                  • Enterprise control

Web3 Library:     Web3.py
                  • Python Ethereum interface
                  • Contract interaction
                  • Transaction management

Node Provider:    Infura / Alchemy
                  • Managed Ethereum nodes
                  • High availability
                  • API access

Wallet:           eth-account
                  • Key management
                  • Transaction signing


DECENTRALIZED STORAGE
────────────────────
IPFS:             go-ipfs / Kubo
                  • Content-addressed storage
                  • Distributed files
                  • Pin critical videos

IPFS Client:      ipfshttpclient (Python)
                  • Upload/download
                  • Pinning service

Alternative:      Arweave
                  • Permanent storage
                  • Pay once, store forever


ADVANCED AI/ML
─────────────
Detection:        Ultralytics YOLOv8/v9/v10
                  • YOLOv10 (latest)
                  • Transformer models

Conversational:   🌟 Real-Time Conversational AI
                  • Multi-turn dialogue with live data
                  • Context-aware conversations
                  • Proactive insights
                  • Intent classification
                  • Real-time streaming updates

Adversarial:      Adversarial Robustness Toolbox (ART)
                  • Defense against attacks
                  • Input sanitization

Explainability:   SHAP / LIME
                  • Model explanations
                  • Feature importance

Model Security:   ModelScan
                  • Scan for backdoors
                  • Malicious model detection


AUTHENTICATION & AUTHORIZATION
──────────────────────────────
OAuth2/OIDC:      Keycloak (Self-hosted)
                  • Identity provider
                  • SSO support
                  • MFA support

Alternative:      Auth0 / Okta
                  • Managed auth
                  • Social login

JWT:              PyJWT
                  • Token generation
                  • Token validation
                  • Claims management

MFA:              pyotp (TOTP)
                  • Two-factor auth
                  • Google Authenticator compatible


MONITORING & SECURITY
────────────────────
SIEM:             Wazuh / ELK Security
                  • Security event monitoring
                  • Intrusion detection
                  • Compliance reporting

WAF:              ModSecurity
                  • Web application firewall
                  • OWASP rules

IDS/IPS:          Suricata
                  • Network intrusion detection
                  • Real-time alerts

Secrets Scanning: TruffleHog / GitGuardian
                  • Detect leaked secrets
                  • Pre-commit hooks


DEPLOYMENT (PRODUCTION)
──────────────────────
Container:        Docker + Docker Compose
                  • Isolated services
                  • Reproducible builds

Orchestration:    Kubernetes (Production)
                  • Auto-scaling
                  • Self-healing
                  • Load balancing

Service Mesh:     Istio (Optional)
                  • mTLS between services
                  • Traffic management
                  • Observability

Secrets:          Sealed Secrets / External Secrets
                  • K8s secret management
                  • Vault integration

Ingress:          Nginx Ingress / Traefik
                  • TLS termination
                  • Rate limiting
                  • WAF rules


ADDITIONAL TOOLS
───────────────
Security Scan:    • Trivy (container scanning)
                  • Bandit (Python security)
                  • Safety (dependency check)

Code Quality:     • SonarQube
                  • CodeQL

Compliance:       • OpenSCAP
                  • Cloud Custodian
```

### Enhanced Requirements Files

**backend/requirements.txt (Advanced):**
```
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-socketio==5.11.0
python-multipart==0.0.6

# Security & Encryption
cryptography==42.0.0
pyjwt[crypto]==2.8.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Blockchain
web3==6.15.0
eth-account==0.10.0
eth-utils==3.0.0

# IPFS
ipfshttpclient==0.8.0a2

# Key Management
hvac==2.1.0  # HashiCorp Vault client

# Computer Vision & AI
opencv-python==4.9.0.80
ultralytics==8.1.0
torch==2.1.2
torchvision==0.16.2

# Adversarial Defense
adversarial-robustness-toolbox==1.17.0

# Explainable AI
shap==0.44.0

# LLM & Embeddings
ollama==0.1.6
sentence-transformers==2.3.1
transformers==4.37.0

# Vector Database
chromadb==0.4.22
# OR qdrant-client==1.7.0

# Primary Database
opensearch-py==2.4.0

# Security Tools
bandit==1.7.6
safety==3.0.1

# Utilities
numpy==1.26.3
pillow==10.2.0
pydantic==2.5.3
python-dotenv==1.0.0
aiofiles==23.2.1

# MCP
jsonschema==4.20.0

# Monitoring
prometheus-client==0.19.0
```

---

## Cryptographic Implementation

### Hash Generation & Verification

```python
import hashlib
import json
from typing import Dict, Any

class CryptoService:
    @staticmethod
    def hash_log(log: Dict[str, Any]) -> str:
        """Generate SHA-256 hash of detection log"""
        # Create canonical representation (sorted keys)
        canonical = json.dumps(log, sort_keys=True, ensure_ascii=True)

        # Generate hash
        hash_object = hashlib.sha256(canonical.encode('utf-8'))
        digest = hash_object.hexdigest()

        return digest

    @staticmethod
    def verify_integrity(log: Dict[str, Any], stored_hash: str) -> bool:
        """Verify log hasn't been tampered"""
        computed_hash = CryptoService.hash_log(log)
        return computed_hash == stored_hash

    @staticmethod
    def merkle_root(hashes: list) -> str:
        """Generate Merkle root from list of hashes"""
        if not hashes:
            return ""

        # Pad to power of 2
        while len(hashes) & (len(hashes) - 1) != 0:
            hashes.append(hashes[-1])

        # Build tree
        while len(hashes) > 1:
            new_level = []
            for i in range(0, len(hashes), 2):
                combined = hashes[i] + hashes[i+1]
                parent = hashlib.sha256(combined.encode()).hexdigest()
                new_level.append(parent)
            hashes = new_level

        return hashes[0]
```

### Digital Signatures

```python
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.backends import default_backend
import base64

class DigitalSignatureService:
    def __init__(self):
        self.backend = default_backend()
        self.private_key = self._load_or_generate_key()
        self.public_key = self.private_key.public_key()

    def _load_or_generate_key(self):
        """Load existing key or generate new ECDSA key pair"""
        try:
            with open('private_key.pem', 'rb') as f:
                private_key = serialization.load_pem_private_key(
                    f.read(),
                    password=None,
                    backend=self.backend
                )
            return private_key
        except FileNotFoundError:
            # Generate new key
            private_key = ec.generate_private_key(
                ec.SECP256R1(),  # P-256 curve
                self.backend
            )

            # Save for future use
            pem = private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )

            with open('private_key.pem', 'wb') as f:
                f.write(pem)

            return private_key

    def sign_data(self, data: Dict[str, Any]) -> str:
        """Generate ECDSA signature for data"""
        # Convert to canonical string
        data_str = json.dumps(data, sort_keys=True)
        data_bytes = data_str.encode('utf-8')

        # Sign
        signature = self.private_key.sign(
            data_bytes,
            ec.ECDSA(hashes.SHA256())
        )

        # Encode to base64 for storage
        return base64.b64encode(signature).decode('utf-8')

    def verify_signature(self, data: Dict[str, Any], signature_b64: str) -> bool:
        """Verify ECDSA signature"""
        try:
            # Decode signature
            signature = base64.b64decode(signature_b64)

            # Convert data to bytes
            data_str = json.dumps(data, sort_keys=True)
            data_bytes = data_str.encode('utf-8')

            # Verify
            self.public_key.verify(
                signature,
                data_bytes,
                ec.ECDSA(hashes.SHA256())
            )

            return True
        except Exception:
            return False

    def get_public_key_pem(self) -> str:
        """Export public key for sharing"""
        pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        return pem.decode('utf-8')
```

---

## Setup and Installation (Advanced)

### Prerequisites (Advanced)

```bash
# Additional Requirements for Advanced Setup

# HashiCorp Vault
curl -fsSL https://apt.releases.hashicorp.com/gpg | sudo apt-key add -
sudo apt-add-repository "deb [arch=amd64] https://apt.releases.hashicorp.com $(lsb_release -cs) main"
sudo apt-get update && sudo apt-get install vault

# IPFS
wget https://dist.ipfs.tech/kubo/v0.24.0/kubo_v0.24.0_linux-amd64.tar.gz
tar -xvzf kubo_v0.24.0_linux-amd64.tar.gz
cd kubo
sudo bash install.sh

# Ethereum Node (Optional - or use Infura)
# Geth
sudo add-apt-repository -y ppa:ethereum/ethereum
sudo apt-get update
sudo apt-get install ethereum
```

### Advanced Configuration

**1. HashiCorp Vault Setup:**
```bash
# Start Vault dev server (for development)
vault server -dev

# In new terminal, set environment
export VAULT_ADDR='http://127.0.0.1:8200'
export VAULT_TOKEN='<dev-token-from-output>'

# Enable KV secrets engine
vault secrets enable -path=surveillance kv-v2

# Store camera encryption key
vault kv put surveillance/camera_keys/phone_1 key=$(openssl rand -hex 32)
```

**2. Blockchain Setup:**
```bash
# Install Node.js dependencies for contract deployment
npm install -g truffle
npm install -g @openzeppelin/contracts

# Create Truffle project
truffle init

# Deploy contract (to Polygon testnet)
truffle migrate --network polygon_mumbai
```

**3. IPFS Setup:**
```bash
# Initialize IPFS
ipfs init

# Start daemon
ipfs daemon

# Verify
ipfs id
```

**4. SSL Certificates:**
```bash
# Install certbot
sudo apt-get install certbot

# Get certificate (for domain)
sudo certbot certonly --standalone -d yourdomain.com

# Certificates will be in:
# /etc/letsencrypt/live/yourdomain.com/fullchain.pem
# /etc/letsencrypt/live/yourdomain.com/privkey.pem
```

**5. Advanced Environment Configuration:**

**backend/.env (Advanced):**
```env
# API Settings
API_HOST=0.0.0.0
API_PORT=8443
DEBUG=False
SECRET_KEY=<generate-with-openssl-rand-hex-32>

# SSL/TLS
SSL_CERT_FILE=/etc/letsencrypt/live/yourdomain.com/fullchain.pem
SSL_KEY_FILE=/etc/letsencrypt/live/yourdomain.com/privkey.pem
FORCE_HTTPS=True

# OpenSearch (Encrypted)
OPENSEARCH_HOST=localhost
OPENSEARCH_PORT=9200
OPENSEARCH_USER=admin
OPENSEARCH_PASSWORD=<strong-password>
OPENSEARCH_USE_SSL=True
OPENSEARCH_VERIFY_CERTS=True

# HashiCorp Vault
VAULT_ADDR=http://localhost:8200
VAULT_TOKEN=<your-vault-token>
VAULT_MOUNT_POINT=surveillance

# Blockchain
BLOCKCHAIN_NETWORK=polygon_mumbai
BLOCKCHAIN_PROVIDER_URL=https://polygon-mumbai.infura.io/v3/<your-api-key>
BLOCKCHAIN_PRIVATE_KEY=<your-wallet-private-key>
BLOCKCHAIN_CONTRACT_ADDRESS=<deployed-contract-address>
BATCH_SIZE=10
GAS_LIMIT=500000

# IPFS
IPFS_API_URL=/ip4/127.0.0.1/tcp/5001
IPFS_GATEWAY_URL=http://localhost:8080

# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3:8b

# Video Processing (Encrypted)
TARGET_FPS=10
MAX_CAMERAS=10
FRAME_ENCRYPTION=True
USE_DTLS_SRTP=True

# Security
JWT_SECRET_KEY=<generate-with-openssl-rand-hex-32>
JWT_ALGORITHM=HS256
JWT_EXPIRATION=900  # 15 minutes
ENABLE_MFA=True
RATE_LIMIT_PER_MINUTE=60

# Monitoring
ENABLE_METRICS=True
PROMETHEUS_PORT=9090
```

---

## Deployment (Production-Ready)

### Docker Compose (Advanced)

**docker-compose.prod.yml:**
```yaml
version: '3.8'

services:
  vault:
    image: vault:latest
    ports:
      - "8200:8200"
    environment:
      - VAULT_DEV_ROOT_TOKEN_ID=myroot
    cap_add:
      - IPC_LOCK
    volumes:
      - vault-data:/vault/data
    networks:
      - secure-network

  ipfs:
    image: ipfs/kubo:latest
    ports:
      - "4001:4001"
      - "5001:5001"
      - "8080:8080"
    volumes:
      - ipfs-data:/data/ipfs
    networks:
      - secure-network

  backend:
    build:
      context: ./backend
      dockerfile: ../docker/Dockerfile.backend.advanced
    ports:
      - "8443:8443"
    environment:
      - VAULT_ADDR=http://vault:8200
      - IPFS_API_URL=/dns/ipfs/tcp/5001
      - OPENSEARCH_HOST=opensearch
    volumes:
      - ./ssl_certs:/app/ssl_certs:ro
      - ./models:/app/models:ro
    depends_on:
      - opensearch
      - vault
      - ipfs
    networks:
      - secure-network
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          memory: 2G

  frontend:
    build:
      context: ./frontend
      dockerfile: ../docker/Dockerfile.frontend
    ports:
      - "443:443"
    environment:
      - REACT_APP_API_URL=https://yourdomain.com:8443
    volumes:
      - ./ssl_certs:/etc/nginx/ssl:ro
    depends_on:
      - backend
    networks:
      - secure-network

  opensearch:
    image: opensearchproject/opensearch:2.11.0
    ports:
      - "9200:9200"
    environment:
      - discovery.type=single-node
      - OPENSEARCH_INITIAL_ADMIN_PASSWORD=YourStrongPassword123!
      - plugins.security.ssl.http.enabled=true
    volumes:
      - opensearch-data:/usr/share/opensearch/data
      - ./opensearch-certs:/usr/share/opensearch/config/certificates:ro
    networks:
      - secure-network

  chromadb:
    image: chromadb/chroma:latest
    ports:
      - "8000:8000"
    volumes:
      - chroma-data:/chroma/chroma
    environment:
      - CHROMA_SERVER_AUTH_CREDENTIALS_PROVIDER=token
      - CHROMA_SERVER_AUTH_CREDENTIALS=<your-secure-token>
    networks:
      - secure-network

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama-data:/root/.ollama
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
    networks:
      - secure-network

  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus-data:/prometheus
    networks:
      - secure-network

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3001:3000"
    volumes:
      - grafana-data:/var/lib/grafana
    depends_on:
      - prometheus
    networks:
      - secure-network

volumes:
  opensearch-data:
  chroma-data:
  ollama-data:
  vault-data:
  ipfs-data:
  prometheus-data:
  grafana-data:

networks:
  secure-network:
    driver: bridge
    ipam:
      config:
        - subnet: 172.20.0.0/16
```

---

## Performance & Scalability (Advanced)

### Expected Performance (Advanced)

```
Single Camera Processing:
- Frame Rate: 15 FPS (with encryption overhead)
- Detection Latency: ~150-200ms per frame
  - TLS decryption: ~5ms
  - YOLO inference: ~100ms
  - Hash generation: ~1ms
  - Blockchain batching: ~5ms (async)
  - Database write: ~10ms
- End-to-end Latency: ~250ms (camera → browser)

Multiple Cameras (5 cameras):
- Combined throughput: 75 FPS
- Per-camera: 15 FPS maintained
- Blockchain batching: Every 10 logs or 5 minutes

Blockchain Operations:
- Store hash (single): ~2-3s (Polygon confirmation)
- Batch store (10 hashes): ~3-4s
- Verification query: <100ms
- Gas cost: ~$0.001-0.005 per batch (Polygon)

Security Overhead:
- TLS encryption/decryption: ~5-10ms
- Hash generation: ~1ms
- Digital signature: ~2-3ms
- Total security overhead: ~10-15ms per frame
```

---

## Compliance & Audit

### Compliance Features

```
GDPR Compliance:
- Right to access: Query all user data
- Right to deletion: Anonymization of video data
- Right to portability: Export detection logs
- Consent management: Camera activation requires consent
- Data minimization: Only store necessary detection data
- Encryption: All PII encrypted at rest and in transit

India DPDP Act Compliance:
- Data fiduciary registration
- Data protection officer appointed
- Breach notification (within 72 hours)
- Cross-border data transfer controls
- Consent management

SOC 2 Type II:
- Access controls (RBAC)
- Encryption (TLS 1.3, AES-256)
- Audit logs (all access logged)
- Change management (versioned deployments)
- Incident response (automated alerts)
```

### Audit Trail

```python
class AuditLogger:
    def __init__(self, blockchain_service):
        self.blockchain = blockchain_service

    def log_access(self, user_id, resource, action, result):
        """Log all access attempts"""
        audit_entry = {
            'timestamp': int(time.time() * 1000),
            'user_id': user_id,
            'resource': resource,
            'action': action,
            'result': result,  # success/failure
            'ip_address': request.remote_addr
        }

        # Hash and store on blockchain
        entry_hash = hash_service.hash_log(audit_entry)
        self.blockchain.add_to_batch(
            f"audit_{audit_entry['timestamp']}",
            audit_entry,
            'audit_trail'
        )

        # Also store in database
        db.audit_logs.insert(audit_entry)
```

---

## Security Best Practices

### Deployment Checklist

```
[ ] SSL/TLS certificates installed and configured
[ ] Firewall rules configured (only necessary ports open)
[ ] Rate limiting enabled on all endpoints
[ ] CORS configured with strict origins
[ ] JWT tokens use short expiration (15 min)
[ ] Refresh token rotation enabled
[ ] All secrets stored in Vault (not in code/env files)
[ ] Database encryption at rest enabled
[ ] Database connections use SSL
[ ] Input validation on all endpoints
[ ] Output encoding to prevent XSS
[ ] CSRF protection enabled
[ ] Security headers configured (HSTS, CSP, etc.)
[ ] Dependency scanning automated (Safety, Bandit)
[ ] Container scanning enabled (Trivy)
[ ] Logging configured for security events
[ ] Monitoring and alerting configured
[ ] Backup and disaster recovery plan
[ ] Incident response plan documented
[ ] Key rotation schedule defined
[ ] Security audit completed
```

---

## Future Enhancements (Advanced)

1. **Zero-Knowledge Proofs**: Prove detection without revealing data
2. **Homomorphic Encryption**: Process encrypted video without decryption
3. **Federated Learning**: Train models without centralizing data
4. **Multi-Party Computation**: Collaborative detection without sharing
5. **Blockchain Sharding**: Scale blockchain storage
6. **Layer 3 Rollups**: Even cheaper blockchain transactions
7. **Post-Quantum Cryptography**: Prepare for quantum computers
8. **Hardware Security Modules (HSM)**: Physical key protection
9. **Trusted Execution Environments (TEE)**: SGX/TrustZone
10. **Differential Privacy**: Privacy-preserving analytics

---

**End of Advanced Implementation Documentation**
