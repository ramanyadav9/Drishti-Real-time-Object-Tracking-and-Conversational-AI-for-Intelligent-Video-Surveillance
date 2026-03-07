"""
Drishti Intelligence Service - Configuration
Pydantic BaseSettings for Ollama, ChromaDB, PostgreSQL (read-only).
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Ollama Cloud
    ollama_api_key: str = ""
    ollama_base_url: str = "https://api.ollama.com"
    ollama_primary_model: str = "devstral-2:123b-cloud"
    ollama_fallback_model: str = "qwen3.5:397b-cloud"
    embedding_model: str = "nomic-embed-text"

    # ChromaDB
    chromadb_path: str = "data/chromadb"

    # PostgreSQL (read-only access to backend DB)
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/drishti_db"

    # Service
    intelligence_port: int = 8100
    sync_interval_seconds: int = 60

    # LLM
    llm_temperature: float = 0.3
    llm_timeout: int = 120
    rag_top_k: int = 8

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


@lru_cache()
def get_settings() -> Settings:
    return Settings()
