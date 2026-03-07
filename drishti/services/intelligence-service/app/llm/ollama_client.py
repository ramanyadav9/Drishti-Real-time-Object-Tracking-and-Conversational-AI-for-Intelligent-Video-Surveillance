"""
Drishti Intelligence Service - Ollama LLM Client
LangChain ChatOllama factory with primary/fallback model support.
"""

import logging
from langchain_ollama import ChatOllama
from app.config import get_settings

logger = logging.getLogger(__name__)

_llm_cache: dict[str, ChatOllama] = {}


def create_llm(model: str) -> ChatOllama:
    settings = get_settings()
    return ChatOllama(
        model=model,
        base_url=settings.ollama_base_url,
        client_kwargs={
            "headers": {"Authorization": f"Bearer {settings.ollama_api_key}"},
            "timeout": settings.llm_timeout,
        },
        temperature=settings.llm_temperature,
    )


def get_primary_llm() -> ChatOllama:
    settings = get_settings()
    key = "primary"
    if key not in _llm_cache:
        _llm_cache[key] = create_llm(settings.ollama_primary_model)
    return _llm_cache[key]


def get_fallback_llm() -> ChatOllama:
    settings = get_settings()
    key = "fallback"
    if key not in _llm_cache:
        _llm_cache[key] = create_llm(settings.ollama_fallback_model)
    return _llm_cache[key]


def get_llm(preference: str | None = None) -> ChatOllama:
    """Get LLM based on preference: 'fast' (primary), 'powerful' (fallback), or None (primary)."""
    if preference == "powerful":
        return get_fallback_llm()
    return get_primary_llm()


