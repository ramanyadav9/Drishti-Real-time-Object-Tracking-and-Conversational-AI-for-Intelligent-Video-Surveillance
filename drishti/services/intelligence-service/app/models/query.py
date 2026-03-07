"""
Drishti Intelligence Service - RAG Query Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional


class QueryRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    top_k: int = Field(default=8, ge=1, le=50)


class RetrievedDocument(BaseModel):
    content: str
    metadata: dict = {}
    relevance_score: float = 0.0


class QueryResult(BaseModel):
    answer: str
    documents: list[RetrievedDocument] = []
    model_used: str = ""
    timing_ms: float = 0.0
