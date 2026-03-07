"""
Drishti Intelligence Service - Response Generator
Wraps LangChain chain invocation with error handling, timing, and model fallback.
"""

import time
import logging
from langchain_core.output_parsers import StrOutputParser

from app.llm.ollama_client import get_llm, create_llm
from app.llm.prompt_templates import direct_query_prompt, report_prompt
from app.config import get_settings

logger = logging.getLogger(__name__)


async def generate_response(
    query: str,
    context: str,
    preference: str | None = None,
) -> tuple[str, str, float]:
    """Generate a response using LLM with fallback.
    Returns (answer, model_used, timing_ms).
    """
    settings = get_settings()
    start = time.time()

    input_data = {"input": query, "context": context}

    # Try primary model
    primary_model = settings.ollama_fallback_model if preference == "powerful" else settings.ollama_primary_model
    try:
        llm = get_llm(preference)
        chain = direct_query_prompt | llm | StrOutputParser()
        result = await chain.ainvoke(input_data)
        elapsed = (time.time() - start) * 1000
        return result, primary_model, elapsed
    except Exception as e:
        logger.warning(f"Primary model ({primary_model}) failed: {e}")

    # Fallback
    fallback_model = settings.ollama_primary_model if preference == "powerful" else settings.ollama_fallback_model
    try:
        llm = create_llm(fallback_model)
        chain = direct_query_prompt | llm | StrOutputParser()
        result = await chain.ainvoke(input_data)
        elapsed = (time.time() - start) * 1000
        return result, fallback_model, elapsed
    except Exception as e:
        logger.error(f"Fallback model ({fallback_model}) also failed: {e}")
        raise


async def generate_report(
    report_type: str,
    report_data: str,
    preference: str | None = None,
) -> tuple[str, str, float]:
    """Generate a report using LLM.
    Returns (report_content, model_used, timing_ms).
    """
    settings = get_settings()
    start = time.time()

    input_data = {"report_type": report_type, "report_data": report_data}

    primary_model = settings.ollama_fallback_model if preference == "powerful" else settings.ollama_primary_model
    try:
        llm = get_llm(preference)
        chain = report_prompt | llm | StrOutputParser()
        result = await chain.ainvoke(input_data)
        elapsed = (time.time() - start) * 1000
        return result, primary_model, elapsed
    except Exception as e:
        logger.warning(f"Primary model ({primary_model}) failed for report: {e}")

    fallback_model = settings.ollama_primary_model if preference == "powerful" else settings.ollama_fallback_model
    try:
        llm = create_llm(fallback_model)
        chain = report_prompt | llm | StrOutputParser()
        result = await chain.ainvoke(input_data)
        elapsed = (time.time() - start) * 1000
        return result, fallback_model, elapsed
    except Exception as e:
        logger.error(f"Fallback model ({fallback_model}) also failed for report: {e}")
        raise
