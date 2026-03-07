"""
Drishti Intelligence Service - RAG Endpoints
Direct RAG query (no conversation memory) + sync management.
"""

from fastapi import APIRouter, HTTPException
from app.models.query import QueryRequest, QueryResult, RetrievedDocument
from app.rag.pipeline import direct_query
from app.rag.embedding_service import sync_events_from_db, get_sync_status

router = APIRouter(prefix="/rag", tags=["rag"])


@router.post("/query", response_model=QueryResult)
async def rag_query(req: QueryRequest):
    try:
        result = await direct_query(text=req.text, top_k=req.top_k)
        documents = [RetrievedDocument(**d) for d in result.get("documents", [])]
        return QueryResult(
            answer=result["answer"],
            documents=documents,
            model_used=result["model_used"],
            timing_ms=result["timing_ms"],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"RAG query failed: {str(e)}")


@router.post("/sync")
async def trigger_sync():
    try:
        result = await sync_events_from_db()
        return {"status": "ok", **result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Sync failed: {str(e)}")


@router.get("/status")
async def sync_status():
    return get_sync_status()
