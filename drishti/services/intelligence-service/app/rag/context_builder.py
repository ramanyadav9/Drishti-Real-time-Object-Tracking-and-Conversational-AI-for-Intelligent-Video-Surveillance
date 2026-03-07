"""
Drishti Intelligence Service - Context Builder
Combines retrieved ChromaDB documents with SQL analytics for LLM context.
"""

import logging
from langchain_core.documents import Document
from app.rag.query_processor import QueryMetadata, INTENT_SUMMARY, INTENT_ZONE_QUERY, INTENT_PERSON_LOOKUP

logger = logging.getLogger(__name__)


def build_context(
    documents: list[Document],
    query_meta: QueryMetadata,
    stats: dict | None = None,
) -> str:
    """Build a formatted context string from retrieved documents and analytics stats."""
    parts = []

    # Add time context
    if query_meta.time_from and query_meta.time_to:
        parts.append(
            f"Time range: {query_meta.time_from.strftime('%Y-%m-%d %H:%M')} to "
            f"{query_meta.time_to.strftime('%Y-%m-%d %H:%M')}"
        )

    # Add analytics stats if available
    if stats:
        stat_lines = []
        if "total_events" in stats:
            stat_lines.append(f"Total events in period: {stats['total_events']}")
        if "event_counts" in stats:
            for etype, count in stats["event_counts"].items():
                stat_lines.append(f"  - {etype}: {count}")
        if "severity_distribution" in stats:
            for sev, count in stats["severity_distribution"].items():
                stat_lines.append(f"  - Severity {sev}: {count}")
        if "zone_counts" in stats:
            for zname, count in stats["zone_counts"].items():
                stat_lines.append(f"  - Zone '{zname}': {count} events")
        if "person_sightings" in stats:
            for person, count in stats["person_sightings"].items():
                stat_lines.append(f"  - {person}: {count} sightings")

        if stat_lines:
            parts.append("Statistics:\n" + "\n".join(stat_lines))

    # Add retrieved event documents
    if documents:
        doc_lines = []
        for i, doc in enumerate(documents, 1):
            doc_lines.append(f"{i}. {doc.page_content}")
        parts.append("Retrieved surveillance events:\n" + "\n".join(doc_lines))
    else:
        parts.append("No matching surveillance events found in the database.")

    return "\n\n".join(parts)


def extract_sources_from_docs(documents: list[Document]) -> list[dict]:
    """Extract source information from retrieved documents for the response."""
    sources = []
    for doc in documents:
        meta = doc.metadata or {}
        source = {
            "event_id": meta.get("id"),
            "event_type": meta.get("event_type"),
            "timestamp": meta.get("timestamp"),
            "description": doc.page_content[:200],
        }
        sources.append(source)
    return sources
