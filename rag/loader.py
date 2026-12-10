import streamlit as st

from config import PDF_PATH
from core.logger import get_logger
from rag.ingestion import process_pdf
from rag.vector_store import VectorStore

log = get_logger()


@st.cache_resource(show_spinner="Loading Secure Multimodal RAG...")
def load_rag_system():
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    log.info("[1/2] Processing PDF (text + images)...")
    data = process_pdf(PDF_PATH)

    vector_store = VectorStore()
    vector_store.build(
        data["text_docs"],
        data["image_docs"],
        data["image_vecs"],
    )

    log.info("[2/2] FAISS indexes ready")

    return {
        "vector_store": vector_store,
        "image_store": data["image_store"],
    }