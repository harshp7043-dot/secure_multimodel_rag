import streamlit as st

from config import NO_INFO, LOGIN_FAILED
from core.auth import get_current_user
from core.permissions import get_allowed_levels
from core.audit import audit
from core.logger import get_logger
from rag.retrieval import retrieve_context
from rag.llm import generate_answer

log = get_logger()


def process_question(query, rag):
    user = get_current_user()
    role = user["role"] if user else "anonymous"
    allowed = get_allowed_levels(role)

    log.info("[1/4] Question received (role=%s)", role)

    # Secure retrieval
    result = retrieve_context(
        query=query,
        vector_store=rag["vector_store"],
        allowed=allowed,
        image_store=rag["image_store"],
    )

    log.info(
        "[2/4] Retrieved %d text chunks, %d images",
        len(result["documents"]),
        len(result["image_ids"]),
    )

    # Restricted content -> ask for login
    if result["requires_login"] and user is None:
        st.session_state.pending_query = query
        audit(user, "auth_challenge", query, decision="restricted content matched")
        log.info("[4/4] Login required for restricted content")
        return {"answer": LOGIN_FAILED, "requires_login": True}

    # Nothing accessible
    if not result["has_content"]:
        audit(user, "no_answer", query, decision="nothing accessible")
        log.info("[4/4] No accessible content")
        return {"answer": NO_INFO, "requires_login": False}

    log.info("[3/4] Generating answer with LLM...")
    answer = generate_answer(
        query=query,
        docs=result["documents"],
        image_ids=result["image_ids"],
        image_store=rag["image_store"],
    )

    sources = [f"Page {doc.metadata['page'] + 1}" for doc in result["documents"]]
    sources.extend(result["image_ids"])

    audit(user, "answered", query, sources=sources, decision="allowed")
    log.info("[4/4] Answer ready")

    return {
        "answer": answer,
        "requires_login": False,
        "documents": result["documents"],
        "image_ids": result["image_ids"],
    }
