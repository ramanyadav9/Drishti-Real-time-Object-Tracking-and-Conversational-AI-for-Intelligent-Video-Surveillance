"""
Drishti Intelligence Service - Query Processor
Classifies user queries and extracts entities for targeted retrieval.
"""

import re
import logging
from datetime import datetime, timedelta
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

# Intent types
INTENT_EVENT_SEARCH = "event_search"
INTENT_PERSON_LOOKUP = "person_lookup"
INTENT_ZONE_QUERY = "zone_query"
INTENT_SUMMARY = "summary"
INTENT_GENERAL = "general"


@dataclass
class QueryMetadata:
    intent: str = INTENT_GENERAL
    time_from: datetime | None = None
    time_to: datetime | None = None
    person_names: list[str] = field(default_factory=list)
    face_ids: list[str] = field(default_factory=list)
    zone_names: list[str] = field(default_factory=list)
    event_types: list[str] = field(default_factory=list)
    keywords: list[str] = field(default_factory=list)


# Keyword patterns for intent classification
_PERSON_KEYWORDS = {"who", "person", "face", "people", "individual", "employee", "visitor", "name"}
_ZONE_KEYWORDS = {"zone", "area", "room", "building", "entrance", "exit", "lobby", "server room", "gate"}
_SUMMARY_KEYWORDS = {"summary", "overview", "report", "total", "how many", "count", "statistics", "stats"}
_EVENT_KEYWORDS = {"alert", "breach", "loitering", "detection", "event", "incident", "restricted"}

# Time patterns
_TIME_PATTERNS = {
    "today": lambda: (datetime.utcnow().replace(hour=0, minute=0, second=0), datetime.utcnow()),
    "yesterday": lambda: (
        (datetime.utcnow() - timedelta(days=1)).replace(hour=0, minute=0, second=0),
        (datetime.utcnow() - timedelta(days=1)).replace(hour=23, minute=59, second=59),
    ),
    "last hour": lambda: (datetime.utcnow() - timedelta(hours=1), datetime.utcnow()),
    "last 24 hours": lambda: (datetime.utcnow() - timedelta(hours=24), datetime.utcnow()),
    "this week": lambda: (datetime.utcnow() - timedelta(days=datetime.utcnow().weekday()), datetime.utcnow()),
    "last week": lambda: (
        datetime.utcnow() - timedelta(days=datetime.utcnow().weekday() + 7),
        datetime.utcnow() - timedelta(days=datetime.utcnow().weekday()),
    ),
}

# Event type mappings
_EVENT_TYPE_MAP = {
    "detection": "detection",
    "detect": "detection",
    "breach": "restricted_breach",
    "restricted": "restricted_breach",
    "loiter": "loitering_alert",
    "loitering": "loitering_alert",
    "entry": "zone_entry",
    "enter": "zone_entry",
    "exit": "zone_exit",
    "left": "zone_exit",
    "state": "state_change",
}


def process_query(query: str) -> QueryMetadata:
    """Parse a user query to extract intent, entities, and time ranges."""
    meta = QueryMetadata()
    q_lower = query.lower().strip()

    # Extract time range
    for pattern, time_fn in _TIME_PATTERNS.items():
        if pattern in q_lower:
            meta.time_from, meta.time_to = time_fn()
            break

    # Extract face IDs (F0001 pattern)
    face_ids = re.findall(r'\bF\d{3,5}\b', query, re.IGNORECASE)
    meta.face_ids = [fid.upper() for fid in face_ids]

    # Extract event types
    for keyword, event_type in _EVENT_TYPE_MAP.items():
        if keyword in q_lower:
            if event_type not in meta.event_types:
                meta.event_types.append(event_type)

    # Classify intent
    words = set(q_lower.split())

    if meta.face_ids or words & _PERSON_KEYWORDS:
        meta.intent = INTENT_PERSON_LOOKUP
    elif words & _ZONE_KEYWORDS:
        meta.intent = INTENT_ZONE_QUERY
        # Try to extract zone name (word after "zone" or "room")
        for trigger in ["zone", "room", "area"]:
            match = re.search(rf'{trigger}\s+["\']?(\w[\w\s]*?)(?:["\']|\s*(?:\?|$|today|yesterday|last|this))', q_lower)
            if match:
                meta.zone_names.append(match.group(1).strip())
    elif words & _SUMMARY_KEYWORDS:
        meta.intent = INTENT_SUMMARY
    elif words & _EVENT_KEYWORDS or meta.event_types:
        meta.intent = INTENT_EVENT_SEARCH
    else:
        meta.intent = INTENT_GENERAL

    return meta
