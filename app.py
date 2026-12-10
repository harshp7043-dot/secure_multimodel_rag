import os

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
import streamlit as st

from core.auth import initialize_auth_state, check_session_expiry
from rag.loader import load_rag_system
from ui.styles import apply_styles
from ui.sidebar import render_sidebar
from ui.components import render_login_message, render_header
from ui.chat import render_chat

# 1. Page configuration (must be the first Streamlit call)
st.set_page_config(
    page_title="Nexora | Secure Multimodal RAG",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Session initialization
initialize_auth_state()

st.session_state.setdefault("chat_history", [])
st.session_state.setdefault("pending_query", None)
st.session_state.setdefault("session_expired", False)

check_session_expiry()

# 3. UI
apply_styles()
render_sidebar()
render_login_message()
render_header()

# 4. RAG system
try:
    rag = load_rag_system()
except Exception as error:
    st.error(f"Could not initialize RAG system: {error}")
    st.stop()

render_chat(rag)

st.caption("Nexora | Secure Multimodal RAG | Access-controlled document retrieval")
