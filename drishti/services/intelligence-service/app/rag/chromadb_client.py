"""
Drishti Intelligence Service - ChromaDB Client
Persistent vector store for surveillance event embeddings.
Uses ChromaDB's built-in default embedding (all-MiniLM-L6-v2 via ONNX, runs locally).
"""

import os
import logging
import chromadb
from langchain_chroma import Chroma
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from app.config import get_settings

logger = logging.getLogger(__name__)

_chroma_client: chromadb.ClientAPI | None = None
_vectorstore: Chroma | None = None
_embedding_fn: DefaultEmbeddingFunction | None = None

COLLECTION_NAME = "surveillance_events"


def get_chroma_client() -> chromadb.ClientAPI:
    global _chroma_client
    if _chroma_client is None:
        settings = get_settings()
        os.makedirs(settings.chromadb_path, exist_ok=True)
        _chroma_client = chromadb.PersistentClient(path=settings.chromadb_path)
        logger.info(f"ChromaDB initialized at {settings.chromadb_path}")
    return _chroma_client


def get_collection() -> chromadb.Collection:
    client = get_chroma_client()
    return client.get_or_create_collection(name=COLLECTION_NAME)


def _get_local_embedding_fn():
    """Get ChromaDB's built-in local embedding function (all-MiniLM-L6-v2 via ONNX).
    Runs entirely on your machine — no API calls needed."""
    global _embedding_fn
    if _embedding_fn is None:
        _embedding_fn = DefaultEmbeddingFunction()
        logger.info("Local embedding model loaded (all-MiniLM-L6-v2)")
    return _embedding_fn


class _LangChainEmbeddingWrapper:
    """Wraps ChromaDB's local embedding function for LangChain Chroma compatibility."""

    def __init__(self):
        self._fn = _get_local_embedding_fn()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._fn(texts)

    def embed_query(self, text: str) -> list[float]:
        return self._fn([text])[0]


def get_vectorstore() -> Chroma:
    global _vectorstore
    if _vectorstore is None:
        settings = get_settings()
        _vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=_LangChainEmbeddingWrapper(),
            persist_directory=settings.chromadb_path,
        )
        logger.info(f"LangChain Chroma vectorstore ready (collection: {COLLECTION_NAME})")
    return _vectorstore


def get_document_count() -> int:
    try:
        collection = get_collection()
        return collection.count()
    except Exception:
        return 0
