"""
Drishti Intelligence Service - Chat Endpoint
Conversational interface with RAG + memory + session report generation.
"""

import os
import logging
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.models.chat import ChatRequest, ChatResponse, ChatSource
from app.rag.pipeline import chat, _sessions
from app.reports.pdf_export import generate_session_report_pdf

logger = logging.getLogger(__name__)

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
        logger.error(f"Chat failed: {e}")
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")


@router.post("/chat/sessions/{session_id}/report")
async def generate_session_report(session_id: str):
    """Generate a PDF intelligence report from a chat session.
    Compiles all Q&A exchanges into a structured PDF document.
    """
    history = _sessions.get(session_id)
    if not history or len(history) < 2:
        raise HTTPException(status_code=404, detail="Session not found or has no exchanges")

    # Convert LangChain messages to simple dicts
    messages = []
    for msg in history:
        messages.append({
            "role": msg.type,
            "content": msg.content,
        })

    # Generate executive summary from the conversation using LLM
    llm_summary = None
    try:
        from app.llm.response_generator import generate_response
        conversation_text = "\n".join(
            f"{'Q' if m['role'] == 'human' else 'A'}: {m['content'][:300]}"
            for m in messages
        )
        summary_prompt = (
            "Summarize this surveillance intelligence session in 3-5 bullet points. "
            "Focus on key findings, alerts, and actionable insights."
        )
        llm_summary, _, _ = await generate_response(
            query=summary_prompt,
            context=conversation_text[:2000],
        )
    except Exception as e:
        logger.warning(f"Failed to generate executive summary: {e}")
        llm_summary = None

    # Generate PDF
    try:
        filepath = generate_session_report_pdf(
            session_id=session_id,
            messages=messages,
            llm_summary=llm_summary,
        )
    except Exception as e:
        logger.error(f"PDF generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

    return {
        "session_id": session_id,
        "report_path": filepath,
        "filename": os.path.basename(filepath),
        "exchanges": len(messages) // 2,
        "has_summary": llm_summary is not None,
    }


@router.get("/chat/sessions/{session_id}/report/download")
async def download_session_report(session_id: str):
    """Generate and download the PDF report for a chat session."""
    result = await generate_session_report(session_id)
    filepath = result["report_path"]

    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Report file not found")

    return FileResponse(
        filepath,
        media_type="application/pdf",
        filename=result["filename"],
    )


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


@router.delete("/chat/sessions/{session_id}")
async def delete_session(session_id: str):
    if session_id in _sessions:
        del _sessions[session_id]
        return {"deleted": True, "session_id": session_id}
    raise HTTPException(status_code=404, detail="Session not found")
