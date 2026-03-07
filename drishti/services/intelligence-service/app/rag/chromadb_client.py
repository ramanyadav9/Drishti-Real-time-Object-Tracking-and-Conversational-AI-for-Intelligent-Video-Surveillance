"""
Drishti Intelligence Service - ChromaDB Client
Persistent vector store for surveillance event embeddings.
"""

import os
import logging
import chromadb
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app.config import get_settings

logger = logging.getLogger(__name__)

_chroma_client: chromadb.ClientAPI | None = None
_vectorstore: Chroma | None = None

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


def get_embeddings() -> OllamaEmbeddings:
    settings = get_settings()
    return OllamaEmbeddings(
        model=settings.embedding_model,
        base_url=settings.ollama_base_url,
        client_kwargs={
            "headers": {"Authorization": f"Bearer {settings.ollama_api_key}"},
        },
    )


def get_vectorstore() -> Chroma:
    global _vectorstore
    if _vectorstore is None:
        settings = get_settings()
        _vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=get_embeddings(),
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
