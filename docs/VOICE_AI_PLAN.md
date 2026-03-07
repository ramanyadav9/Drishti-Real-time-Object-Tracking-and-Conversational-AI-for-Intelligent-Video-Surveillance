# Drishti — Voice Conversational AI Plan

## 1. Overview

Add real-time voice conversation to Drishti's Intelligence Chat using **LiveKit Agents**. Users can talk to the surveillance AI assistant with their voice — same RAG pipeline, same LLM, just voice input/output on top.

**Key Principle:** No new LLM or RAG pipeline. The voice agent is a thin wrapper that converts speech → text, sends it through the existing `pipeline.chat()`, and converts the response back to speech.

```
┌──────────────────────────────────────────────────────────────┐
│                    EXISTING (unchanged)                       │
│                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │ ChromaDB │    │ RAG      │    │ Ollama   │              │
│  │ Vectors  │───▶│ Pipeline │───▶│ Cloud    │              │
│  └──────────┘    └──────────┘    │ LLM      │              │
│                       ▲          └──────────┘              │
│                       │                                      │
├───────────────────────┼──────────────────────────────────────┤
│                       │          NEW (voice layer)           │
│                       │                                      │
│  ┌──────────┐    ┌────┴─────┐    ┌──────────┐              │
│  │ User     │    │ LiveKit  │    │ User     │              │
│  │ speaks   │───▶│ Voice    │───▶│ hears    │              │
│  │ (mic)    │ STT│ Agent    │TTS │ (speaker)│              │
│  └──────────┘    └──────────┘    └──────────┘              │
│                       │                                      │
│                  ┌────┴─────┐                                │
│                  │ LiveKit  │                                │
│                  │ Server   │                                │
│                  │ (WebRTC) │                                │
│                  └──────────┘                                │
└──────────────────────────────────────────────────────────────┘
```

---

## 2. Architecture

### Flow

```
1. User clicks "Voice Mode" in Chat UI
2. Frontend requests a LiveKit room token from backend
3. Frontend joins LiveKit room via WebRTC (audio only)
4. LiveKit Voice Agent (Python) is already connected to the room
5. User speaks → LiveKit streams audio to Agent
6. Agent: Audio → STT (Deepgram/Whisper) → text
7. Agent: text → pipeline.chat(text, session_id) → answer text
8. Agent: answer text → TTS (Cartesia/ElevenLabs) → audio
9. Agent: streams audio back to user via LiveKit
10. Frontend shows live transcript + plays audio
```

### Components

| Component | Technology | Purpose |
|-----------|-----------|---------|
| LiveKit Server | LiveKit Cloud or Docker | WebRTC media routing |
| Voice Agent | `livekit-agents` (Python) | STT → chat pipeline → TTS |
| STT | Deepgram / Whisper / Google | Speech to text |
| TTS | Cartesia / ElevenLabs / OpenAI | Text to speech |
| LLM + RAG | Existing `pipeline.chat()` | Surveillance AI answers |
| Frontend | `@livekit/components-react` | Voice UI + transcripts |

---

## 3. New Files & Changes

### New Files (~5 files)

```
intelligence-service/
├── app/
│   ├── voice/
│   │   ├── __init__.py              # Package init
│   │   ├── agent.py                 # LiveKit voice agent
│   │   │                            #   - Connects to LiveKit room
│   │   │                            #   - STT → pipeline.chat() → TTS
│   │   │                            #   - Handles turn detection, VAD
│   │   └── token.py                 # LiveKit token generation
│   │                                #   - Creates room tokens for frontend
│   │                                #   - Room naming per session
│   └── api/
│       └── voice.py                 # NEW: Voice API endpoints
│                                    #   - POST /voice/token (get room token)
│                                    #   - GET /voice/status (agent status)

frontend/src/
├── pages/Chat/
│   └── VoiceMode.jsx               # NEW: Voice conversation UI
│                                    #   - LiveKit room connection
│                                    #   - Animated waveform/orb
│                                    #   - Live transcript display
│                                    #   - Mute/end controls
├── services/
│   └── voiceApi.js                  # NEW: Voice API calls
│                                    #   - getToken() → room token
```

### Modified Files (~3 files)

```
intelligence-service/
├── app/main.py                      # Mount voice router + start agent worker
├── requirements.txt                 # Add livekit-agents, plugins
├── .env.example                     # Add LIVEKIT_URL, API_KEY, API_SECRET

frontend/src/
├── pages/Chat/index.jsx             # Add voice/text mode toggle
├── package.json                     # Add @livekit/components-react
```

---

## 4. Backend: Voice Agent (`agent.py`)

```python
# Pseudocode — actual implementation will follow LiveKit Agents SDK

from livekit.agents import AgentSession, Agent
from livekit.plugins import silero
from app.rag.pipeline import chat  # REUSE existing pipeline

class DrishtiVoiceAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""You are Drishti, an AI surveillance assistant.
            Answer questions about security events, cameras, zones, and alerts.
            Keep responses concise for voice — 2-3 sentences max."""
        )

    async def on_user_message(self, message: str, session_id: str):
        # Call the SAME pipeline.chat() that text chat uses
        result = await chat(
            message=message,
            session_id=session_id,
        )
        return result["answer"]

# Agent session configuration
session = AgentSession(
    stt="deepgram/nova-3:multi",          # STT provider (configurable)
    llm=custom_llm_adapter,                # Wraps pipeline.chat()
    tts="cartesia/sonic-3:<voice-id>",     # TTS provider (configurable)
    vad=silero.VAD.load(),                 # Voice Activity Detection
)
```

### Key Design Decisions

1. **LLM adapter**: LiveKit expects a standard LLM interface, but we want to use our RAG pipeline instead. We'll create a thin adapter that implements LiveKit's LLM interface but internally calls `pipeline.chat()`.

2. **Session continuity**: Voice sessions share the same `session_id` format as text chat, so switching between voice and text maintains conversation context.

3. **Concise responses**: Voice system prompt is tuned for brevity — "2-3 sentences max" since long text sounds unnatural when spoken.

---

## 5. Frontend: Modern Voice UI

### Design Inspiration

**Gemini Voice Mode:**
- Full-screen overlay when active
- Animated glowing orb/waveform in center
- Pulsates with user's voice amplitude
- Changes color when AI is speaking vs listening
- Minimal controls: mute, end call

**Perplexity Voice:**
- Clean dark interface
- Live transcript scrolling below
- Voice waveform visualization
- Smooth transitions between states

### UI States

```
┌─────────────────────────────────────────────┐
│                                             │
│            IDLE STATE                       │
│                                             │
│         ┌───────────────┐                   │
│         │   ◉  Start    │                   │
│         │   Voice Chat  │                   │
│         └───────────────┘                   │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│            LISTENING STATE                  │
│                                             │
│              ╭─────╮                        │
│             ╱  ◉◉◉  ╲    ← Blue pulsing    │
│            │  ◉◉◉◉◉  │     orb (user's     │
│             ╲  ◉◉◉  ╱      audio amplitude) │
│              ╰─────╯                        │
│                                             │
│         "Listening..."                      │
│                                             │
│    ┌──────────────────────────────────┐     │
│    │ Live transcript appears here...  │     │
│    └──────────────────────────────────┘     │
│                                             │
│         [🔇 Mute]    [✕ End]               │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│            SPEAKING STATE                   │
│                                             │
│              ╭─────╮                        │
│             ╱ ◉◉◉◉◉ ╲   ← Green/purple     │
│            │ ◉◉◉◉◉◉◉ │    animated orb     │
│             ╲ ◉◉◉◉◉ ╱    (AI speaking)     │
│              ╰─────╯                        │
│                                             │
│         "Drishti is speaking..."            │
│                                             │
│    ┌──────────────────────────────────┐     │
│    │ AI response transcript here...   │     │
│    └──────────────────────────────────┘     │
│                                             │
│         [🔇 Mute]    [✕ End]               │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│            PROCESSING STATE                 │
│                                             │
│              ╭─────╮                        │
│             ╱  ···  ╲    ← Subtle pulse     │
│            │  ·····  │    (thinking)        │
│             ╲  ···  ╱                       │
│              ╰─────╯                        │
│                                             │
│         "Processing..."                     │
│                                             │
└─────────────────────────────────────────────┘
```

### Voice Mode Component (VoiceMode.jsx)

```
Layout:
├── Full-screen overlay (dark, semi-transparent backdrop)
├── Center: Animated orb/waveform
│   ├── CSS/Canvas animation
│   ├── Responds to audio levels (user mic + agent audio)
│   ├── Color states:
│   │   ├── Blue pulse → Listening (user speaking)
│   │   ├── Purple/green glow → AI speaking
│   │   └── Subtle white breathe → Idle/processing
├── Below orb: Status text ("Listening...", "Drishti is speaking...")
├── Below status: Live transcript area
│   ├── User messages (right-aligned, dimmed)
│   └── AI responses (left-aligned, bright)
├── Bottom: Controls
│   ├── Mute/unmute mic button
│   ├── End voice session button
│   └── Switch to text mode button
└── Top-right: Close/minimize button
```

### Integration with Text Chat

```
Chat Page (index.jsx)
├── Header with voice/text toggle
│   ├── [💬 Text] [🎙 Voice]   ← Tab-style toggle
│
├── Text Mode (existing ChatWindow)
│   └── ... (already built)
│
├── Voice Mode (new VoiceMode.jsx)
│   └── Full-screen overlay with orb + transcript
│
└── Shared session_id between voice and text
    (switch mid-conversation seamlessly)
```

---

## 6. STT/TTS Provider Options

### STT (Speech-to-Text) — Choose One

| Provider | Quality | Latency | Free Tier | API Key |
|----------|---------|---------|-----------|---------|
| **Deepgram Nova-3** | Excellent | ~300ms | 200 hrs free | DEEPGRAM_API_KEY |
| OpenAI Whisper | Very good | ~500ms | Pay-per-use | OPENAI_API_KEY |
| Google Cloud STT | Very good | ~400ms | 60 min/month | GOOGLE_CREDENTIALS |
| LiveKit Inference* | Good | ~350ms | Included | None (uses LiveKit key) |

*LiveKit Inference routes through LiveKit Cloud — simplest setup.

### TTS (Text-to-Speech) — Choose One

| Provider | Voice Quality | Latency | Free Tier | API Key |
|----------|-------------|---------|-----------|---------|
| **Cartesia Sonic-3** | Very natural | ~200ms | Limited free | CARTESIA_API_KEY |
| ElevenLabs Flash v2 | Premium | ~300ms | 10k chars/month | ELEVENLABS_API_KEY |
| OpenAI TTS | Good | ~400ms | Pay-per-use | OPENAI_API_KEY |
| Deepgram Aura-2 | Good | ~250ms | Included in plan | DEEPGRAM_API_KEY |
| LiveKit Inference* | Good | ~300ms | Included | None (uses LiveKit key) |

**Recommendation:** Start with **LiveKit Inference** for both STT and TTS (zero extra API keys needed — just LiveKit credentials). Upgrade to Deepgram + Cartesia later for better quality.

---

## 7. Environment Variables

Add to `intelligence-service/.env`:

```bash
# LiveKit (required for voice)
LIVEKIT_URL=wss://your-app.livekit.cloud    # or ws://localhost:7880 for self-hosted
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# STT/TTS (optional — only if using third-party providers)
DEEPGRAM_API_KEY=                           # If using Deepgram
CARTESIA_API_KEY=                           # If using Cartesia
ELEVENLABS_API_KEY=                         # If using ElevenLabs
OPENAI_API_KEY=                             # If using OpenAI Whisper/TTS
```

---

## 8. Dependencies

### Backend (intelligence-service/requirements.txt)

```
# Add to existing requirements.txt:
livekit-agents[silero,turn-detector]~=1.4
livekit-plugins-openai                      # For Ollama adapter (uses OpenAI-compatible interface)
# Optional - pick based on provider choice:
# livekit-plugins-deepgram
# livekit-plugins-cartesia
# livekit-plugins-elevenlabs
```

### Frontend (package.json)

```
# Add:
livekit-client
@livekit/components-react
@livekit/components-styles
```

---

## 9. Implementation Steps

| # | Task | Files | Effort |
|---|------|-------|--------|
| 1 | Create `app/voice/__init__.py` and `agent.py` — LiveKit agent wrapping `pipeline.chat()` | 2 files | Medium |
| 2 | Create `app/voice/token.py` — Room token generation | 1 file | Small |
| 3 | Create `app/api/voice.py` — Token endpoint | 1 file | Small |
| 4 | Update `app/main.py` — Mount voice router, start agent worker | Edit | Small |
| 5 | Update `requirements.txt` and `.env.example` | Edit | Tiny |
| 6 | Create `frontend/src/services/voiceApi.js` — Token fetch | 1 file | Small |
| 7 | Create `frontend/src/pages/Chat/VoiceMode.jsx` — Full voice UI with animated orb, transcript, controls | 1 file | Large |
| 8 | Update `frontend/src/pages/Chat/index.jsx` — Add voice/text toggle | Edit | Small |
| 9 | Install frontend deps (`livekit-client`, `@livekit/components-react`) | npm | Tiny |
| 10 | Test end-to-end: speak → hear AI response | Manual | Medium |

**Estimated total: ~6 new files, ~4 edits.**

---

## 10. LiveKit Server Setup

### Option A: LiveKit Cloud (Recommended for start)

1. Sign up at [livekit.io](https://livekit.io) (free tier available)
2. Create a project → get `LIVEKIT_URL`, `API_KEY`, `API_SECRET`
3. No infrastructure to manage

### Option B: Self-hosted (Docker)

```bash
docker run --rm -p 7880:7880 -p 7881:7881 -p 7882:7882/udp \
  -e LIVEKIT_KEYS="devkey:secret" \
  livekit/livekit-server
```

---

## 11. Running the Voice Agent

```bash
cd drishti/services/intelligence-service

# Download VAD model files
python -m app.voice.agent download-files

# Test in console mode (terminal-based, no browser needed)
python -m app.voice.agent console

# Production: connect to LiveKit server
python -m app.voice.agent start
```

---

## 12. Voice-Specific Prompt Tuning

The voice agent uses a modified system prompt optimized for spoken responses:

- **Shorter answers** — 2-3 sentences max (long text sounds unnatural)
- **No markdown/formatting** — plain text only (bullet points don't work in speech)
- **Conversational tone** — less formal than text responses
- **Numbers spoken out** — "three people" not "3 people"
- **Confirmations** — "Got it, checking now..." before long operations

---

## 13. Session Continuity (Voice ↔ Text)

Both voice and text modes share the same `session_id` system:

```
User: (voice) "How many alerts today?"
AI:   (voice) "There were 12 alerts today, 3 of them high severity."

User: [switches to text mode]
User: (text) "Tell me more about the high severity ones"
AI:   (text) "The 3 high severity alerts were: ..."  ← remembers voice context
```

This works because both modes call `pipeline.chat(message, session_id)` with the same session ID.

---

## 14. Future Enhancements

- **Wake word detection** — "Hey Drishti, ..." to activate without button
- **Multi-language** — LiveKit supports 90+ languages for STT
- **Voice profiles** — Different TTS voices for different alert types
- **Push-to-talk mode** — Alternative to continuous listening
- **SIP integration** — Call in from a phone to query the system
