"""
Drishti Intelligence Service - Chat Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: Optional[str] = Field(default=None, description="Session ID for conversation memory")
    model_preference: Optional[str] = Field(default=None, description="'fast' or 'powerful'")


class ChatSource(BaseModel):
    event_id: Optional[int] = None
    event_type: Optional[str] = None
    timestamp: Optional[str] = None
    description: Optional[str] = None
    relevance_score: Optional[float] = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[ChatSource] = []
    model_used: str = ""
    session_id: str = ""
    timing_ms: float = 0.0
