"""
Drishti Intelligence Service - Health Check Endpoint
"""

import httpx
from fastapi import APIRouter
from app.config import get_settings
from app.rag.chromadb_client import get_document_count
from app.rag.embedding_service import get_sync_status

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    settings = get_settings()

    # ChromaDB status
    try:
        doc_count = get_document_count()
        chromadb_ok = True
    except Exception as e:
        doc_count = 0
        chromadb_ok = False

    # Ollama reachability
    ollama_ok = False
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(
                f"{settings.ollama_base_url}/api/tags",
                headers={"Authorization": f"Bearer {settings.ollama_api_key}"},
            )
            ollama_ok = resp.status_code == 200
    except Exception:
        pass

    sync_status = get_sync_status()

    return {
        "status": "healthy" if chromadb_ok else "degraded",
        "chromadb": {"ok": chromadb_ok, "document_count": doc_count},
        "ollama": {"ok": ollama_ok, "base_url": settings.ollama_base_url},
        "sync": sync_status,
        "models": {
            "primary": settings.ollama_primary_model,
            "fallback": settings.ollama_fallback_model,
            "embedding": settings.embedding_model,
        },
    }
