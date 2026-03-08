"""
Drishti Intelligence Service - RAG Pipeline
Main retrieval-augmented generation chain using LangChain.
"""

import time
import uuid
import logging
try:
    from langchain.chains import create_retrieval_chain
    from langchain.chains.combine_documents import create_stuff_documents_chain
    from langchain.chains.history_aware_retriever import create_history_aware_retriever
except ImportError:
    from langchain.chains.retrieval import create_retrieval_chain
    from langchain.chains.combine_documents import create_stuff_documents_chain
    from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

from app.config import get_settings
from app.llm.ollama_client import get_llm, create_llm
from app.llm.prompt_templates import rag_prompt, contextualize_question_prompt, direct_query_prompt
from app.rag.chromadb_client import get_vectorstore
from app.rag.query_processor import process_query, QueryMetadata
from app.rag.context_builder import build_context, extract_sources_from_docs
from app.analytics.event_stats import get_stats_for_query

logger = logging.getLogger(__name__)

# In-memory conversation sessions {session_id: [messages]}
_sessions: dict[str, list] = {}
MAX_HISTORY = 20


def _get_history(session_id: str) -> list:
    return _sessions.get(session_id, [])


def _add_to_history(session_id: str, human_msg: str, ai_msg: str):
    if session_id not in _sessions:
        _sessions[session_id] = []
    _sessions[session_id].append(HumanMessage(content=human_msg))
    _sessions[session_id].append(AIMessage(content=ai_msg))
    # Trim to max history
    if len(_sessions[session_id]) > MAX_HISTORY * 2:
        _sessions[session_id] = _sessions[session_id][-(MAX_HISTORY * 2):]


async def chat(
    message: str,
    session_id: str | None = None,
    model_preference: str | None = None,
) -> dict:
    """Main chat endpoint: RAG + conversation history.
    Returns dict with answer, sources, model_used, session_id, timing_ms.
    """
    settings = get_settings()
    start = time.time()

    if not session_id:
        session_id = str(uuid.uuid4())

    # Parse query
    query_meta = process_query(message)

    # Get analytics stats
    stats = await get_stats_for_query(query_meta)

    # Get retriever
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": settings.rag_top_k})

    chat_history = _get_history(session_id)

    # Determine model
    primary_model = settings.ollama_fallback_model if model_preference == "powerful" else settings.ollama_primary_model
    fallback_model = settings.ollama_primary_model if model_preference == "powerful" else settings.ollama_fallback_model

    model_used = primary_model
    answer = ""
    sources = []

    for attempt_model in [primary_model, fallback_model]:
        try:
            llm = create_llm(attempt_model) if attempt_model != primary_model else get_llm(model_preference)

            # Build history-aware retriever
            history_aware_retriever = create_history_aware_retriever(
                llm, retriever, contextualize_question_prompt
            )

            # Build QA chain
            qa_chain = create_stuff_documents_chain(llm, rag_prompt)

            # Combine into retrieval chain
            rag_chain = create_retrieval_chain(history_aware_retriever, qa_chain)

            # Invoke
            result = await rag_chain.ainvoke({
                "input": message,
                "chat_history": chat_history,
            })

            answer = result.get("answer", "")
            context_docs = result.get("context", [])
            sources = extract_sources_from_docs(context_docs)
            model_used = attempt_model

            # If we have stats but they weren't in the retrieved context, append them
            if stats and not answer:
                context_str = build_context(context_docs, query_meta, stats)
                chain = direct_query_prompt | llm | StrOutputParser()
                answer = await chain.ainvoke({"input": message, "context": context_str})

            break

        except Exception as e:
            logger.warning(f"Model {attempt_model} failed: {e}")
            if attempt_model == fallback_model:
                raise
            model_used = fallback_model
            continue

    # Save to history
    _add_to_history(session_id, message, answer)

    elapsed = (time.time() - start) * 1000
    return {
        "answer": answer,
        "sources": sources,
        "model_used": model_used,
        "session_id": session_id,
        "timing_ms": round(elapsed, 2),
    }


async def direct_query(text: str, top_k: int = 8, preference: str | None = None) -> dict:
    """Direct RAG query without conversation memory.
    Returns dict with answer, documents, model_used, timing_ms.
    """
    settings = get_settings()
    start = time.time()

    query_meta = process_query(text)
    stats = await get_stats_for_query(query_meta)

    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search_with_relevance_scores(text, k=top_k)

    documents = [doc for doc, score in docs]
    scores = [score for doc, score in docs]

    context_str = build_context(documents, query_meta, stats)

    primary_model = settings.ollama_fallback_model if preference == "powerful" else settings.ollama_primary_model
    fallback_model = settings.ollama_primary_model if preference == "powerful" else settings.ollama_fallback_model

    model_used = primary_model
    answer = ""

    for attempt_model in [primary_model, fallback_model]:
        try:
            llm = create_llm(attempt_model) if attempt_model != primary_model else get_llm(preference)
            chain = direct_query_prompt | llm | StrOutputParser()
            answer = await chain.ainvoke({"input": text, "context": context_str})
            model_used = attempt_model
            break
        except Exception as e:
            logger.warning(f"Model {attempt_model} failed: {e}")
            if attempt_model == fallback_model:
                raise
            continue

    elapsed = (time.time() - start) * 1000

    retrieved_docs = []
    for i, (doc, score) in enumerate(docs):
        retrieved_docs.append({
            "content": doc.page_content,
            "metadata": doc.metadata or {},
            "relevance_score": round(score, 4) if score else 0.0,
        })

    return {
        "answer": answer,
        "documents": retrieved_docs,
        "model_used": model_used,
        "timing_ms": round(elapsed, 2),
    }
