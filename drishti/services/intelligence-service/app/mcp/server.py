"""
Drishti Intelligence Service - MCP Tool Router
Routes parsed queries to the right tools based on intent, then combines
all tool results into rich context for the LLM.
Enforces a total context budget to avoid overwhelming the LLM.
"""

import logging
from app.rag.query_processor import (
    QueryMetadata,
    INTENT_EVENT_SEARCH,
    INTENT_PERSON_LOOKUP,
    INTENT_ZONE_QUERY,
    INTENT_SUMMARY,
    INTENT_GENERAL,
)
from app.mcp.tools import (
    tool_event_stats,
    tool_person_tracker,
    tool_zone_monitor,
    tool_recent_events,
    tool_occupancy,
    MAX_TOTAL_CONTEXT,
)

logger = logging.getLogger(__name__)


def _budget_combine(results: list[str]) -> str:
    """Combine tool results respecting the total context budget."""
    combined = []
    total = 0
    for r in results:
        if not r:
            continue
        if total + len(r) > MAX_TOTAL_CONTEXT:
            remaining = MAX_TOTAL_CONTEXT - total
            if remaining > 200:
                combined.append(r[:remaining] + "\n... (context budget reached)")
            break
        combined.append(r)
        total += len(r) + 2  # +2 for separator newlines
    return "\n\n".join(combined)


async def run_tools_for_query(query_meta: QueryMetadata) -> str:
    """Run the appropriate MCP tools based on parsed query intent.
    Returns a combined context string within the context budget.
    """
    results = []
    time_from = query_meta.time_from
    time_to = query_meta.time_to

    intent = query_meta.intent

    try:
        if intent == INTENT_PERSON_LOOKUP:
            person_name = query_meta.person_names[0] if query_meta.person_names else None
            face_id = query_meta.face_ids[0] if query_meta.face_ids else None
            results.append(await tool_person_tracker(
                person_name=person_name, face_id=face_id,
                time_from=time_from, time_to=time_to,
            ))

        elif intent == INTENT_ZONE_QUERY:
            zone_name = query_meta.zone_names[0] if query_meta.zone_names else None
            results.append(await tool_zone_monitor(
                zone_name=zone_name, time_from=time_from, time_to=time_to,
            ))
            event_type = query_meta.event_types[0] if query_meta.event_types else None
            results.append(await tool_recent_events(
                event_type=event_type, zone_name=zone_name,
                time_from=time_from, time_to=time_to,
            ))

        elif intent == INTENT_SUMMARY:
            results.append(await tool_event_stats(time_from, time_to))
            results.append(await tool_zone_monitor(time_from=time_from, time_to=time_to))

        elif intent == INTENT_EVENT_SEARCH:
            event_type = query_meta.event_types[0] if query_meta.event_types else None
            zone_name = query_meta.zone_names[0] if query_meta.zone_names else None
            person_name = query_meta.person_names[0] if query_meta.person_names else None
            results.append(await tool_recent_events(
                event_type=event_type, zone_name=zone_name, person_name=person_name,
                time_from=time_from, time_to=time_to,
            ))
            results.append(await tool_event_stats(time_from, time_to))

        else:
            # General — just stats + recent events
            results.append(await tool_event_stats(time_from, time_to))
            results.append(await tool_recent_events(
                time_from=time_from, time_to=time_to,
            ))

    except Exception as e:
        logger.error(f"MCP tool execution failed: {e}")
        results.append(f"Tool error: {e}")

    combined = _budget_combine(results)
    logger.info(f"MCP tools: intent={intent}, {len(combined)} chars context")
    return combined
