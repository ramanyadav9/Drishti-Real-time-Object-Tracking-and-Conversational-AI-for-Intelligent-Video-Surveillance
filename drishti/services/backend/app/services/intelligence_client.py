"""
Drishti Backend - Intelligence Service Client
Async httpx client to communicate with the intelligence service at port 8100.
"""

import logging
import httpx
from app.config import get_settings

logger = logging.getLogger(__name__)

INTELLIGENCE_BASE_URL = "http://localhost:8100"
TIMEOUT = httpx.Timeout(120.0, connect=10.0)


async def chat(message: str, session_id: str | None = None, model_preference: str | None = None) -> dict:
    """Send a chat message to the intelligence service."""
    payload = {"message": message}
    if session_id:
        payload["session_id"] = session_id
    if model_preference:
        payload["model_preference"] = model_preference

    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        resp = await client.post(f"{INTELLIGENCE_BASE_URL}/chat", json=payload)
        resp.raise_for_status()
        return resp.json()


async def query(text: str, top_k: int = 8) -> dict:
    """Direct RAG query to the intelligence service."""
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        resp = await client.post(
            f"{INTELLIGENCE_BASE_URL}/rag/query",
            json={"text": text, "top_k": top_k},
        )
        resp.raise_for_status()
        return resp.json()


async def generate_report(report_type: str, date_from=None, date_to=None, zone_name=None, event_id=None) -> dict:
    """Request a report from the intelligence service."""
    payload = {"type": report_type}
    if date_from:
        payload["date_from"] = str(date_from)
    if date_to:
        payload["date_to"] = str(date_to)
    if zone_name:
        payload["zone_name"] = zone_name
    if event_id:
        payload["event_id"] = event_id

    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        resp = await client.post(f"{INTELLIGENCE_BASE_URL}/reports/generate", json=payload)
        resp.raise_for_status()
        return resp.json()


async def get_health() -> dict:
    """Check intelligence service health."""
    async with httpx.AsyncClient(timeout=httpx.Timeout(10.0)) as client:
        resp = await client.get(f"{INTELLIGENCE_BASE_URL}/health")
        resp.raise_for_status()
        return resp.json()
