import streamlit as st

from core.auth import is_authenticated
from services.query_service import process_question
from ui.components import display_answer


def _render_history():
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def _handle_pending_query(rag):
    """Continue a question that was waiting for the user to log in."""
    pending_query = st.session_state.pending_query

    if not (pending_query and is_authenticated()):
        return

    st.session_state.pending_query = None

    with st.chat_message("assistant"):
        with st.spinner("Searching authorized documents..."):
            result = process_question(pending_query, rag)

            if result["requires_login"]:
                st.warning("Please sign in to access this information.")
            else:
                display_answer(result, rag)
                st.session_state.chat_history.extend([
                    {"role": "user", "content": pending_query},
                    {"role": "assistant", "content": result["answer"]},
                ])


def _handle_new_query(rag, query):
    st.session_state.chat_history.append({"role": "user", "content": query})

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = process_question(query, rag)

                if result["requires_login"]:
                    st.warning(
                        "🔒 Additional verification is required. "
                        "Please sign in using the sidebar. "
                        "Your question will be continued after login."
                    )
                else:
                    display_answer(result, rag)
                    st.session_state.chat_history.append(
                        {"role": "assistant", "content": result["answer"]}
                    )
            except Exception as error:
                st.error(f"Something went wrong: {error}")


def render_chat(rag):
    _render_history()
    _handle_pending_query(rag)

    query = st.chat_input("Ask something about your company documents...")
    if query:
        _handle_new_query(rag, query)