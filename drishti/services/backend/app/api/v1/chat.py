"""
Drishti Backend - Chat Proxy Endpoint
Proxies chat requests to the intelligence service. Requires JWT auth.
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from app.core.security import get_current_user, User
from app.services import intelligence_client

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[str] = None
    model_preference: Optional[str] = None


@router.post("")
async def chat(req: ChatRequest, current_user: User = Depends(get_current_user)):
    try:
        result = await intelligence_client.chat(
            message=req.message,
            session_id=req.session_id,
            model_preference=req.model_preference,
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Intelligence service error: {str(e)}")


@router.get("/sessions/{session_id}")
async def get_session(session_id: str, current_user: User = Depends(get_current_user)):
    try:
        import httpx
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(f"http://localhost:8100/chat/sessions/{session_id}")
            resp.raise_for_status()
            return resp.json()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Intelligence service error: {str(e)}")
