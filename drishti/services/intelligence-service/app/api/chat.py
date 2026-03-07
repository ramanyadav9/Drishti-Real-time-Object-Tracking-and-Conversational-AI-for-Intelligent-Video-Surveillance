"""
Drishti Intelligence Service - Chat Endpoint
Main conversational interface with RAG + memory.
"""

from fastapi import APIRouter, HTTPException
from app.models.chat import ChatRequest, ChatResponse, ChatSource
from app.rag.pipeline import chat, _sessions

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    try:
        result = await chat(
            message=req.message,
            session_id=req.session_id,
            model_preference=req.model_preference,
        )
        sources = [ChatSource(**s) for s in result.get("sources", [])]
        return ChatResponse(
            answer=result["answer"],
            sources=sources,
            model_used=result["model_used"],
            session_id=result["session_id"],
            timing_ms=result["timing_ms"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")


@router.get("/chat/sessions/{session_id}")
async def get_session_history(session_id: str):
    history = _sessions.get(session_id)
    if history is None:
        raise HTTPException(status_code=404, detail="Session not found")

    messages = []
    for msg in history:
        messages.append({
            "role": msg.type,
            "content": msg.content,
        })
    return {"session_id": session_id, "messages": messages}


@router.get("/chat/sessions")
async def list_sessions():
    return {
        "sessions": [
            {"session_id": sid, "message_count": len(msgs)}
            for sid, msgs in _sessions.items()
        ]
    }
