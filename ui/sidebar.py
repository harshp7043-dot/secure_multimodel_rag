import streamlit as st

from core.auth import authenticate_user, logout_user, get_current_user
from core.permissions import get_allowed_levels
from core.audit import audit


def _render_user_panel(user):
    st.success("Authenticated")
    st.markdown(f"**{user['name']}**\n\nRole: `{user['role'].upper()}`")

    st.markdown("**Accessible classifications**")
    for level in sorted(get_allowed_levels(user["role"])):
        st.write(f"✓ {level}")

    if st.button("Logout", use_container_width=True):
        audit(user, "logout")
        logout_user()
        st.rerun()


def _render_login_form():
    st.info("Anonymous access")
    st.markdown("### Sign in")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", use_container_width=True)

        if not submitted:
            return

        if not username or not password:
            st.error("Enter both username and password.")
            return

        authenticated_user, error = authenticate_user(username, password)

        if authenticated_user:
            audit(authenticated_user, "login_success")
            st.success("Login successful!")
            st.rerun()
        else:
            audit(None, "login_failed", decision="authentication failed")
            st.error(error)


def render_sidebar():
    with st.sidebar:
        st.markdown("## 🔐 Nexora")
        st.caption("Secure Multimodal RAG")
        st.divider()

        user = get_current_user()
        if user:
            _render_user_panel(user)
        else:
            _render_login_form()

        st.divider()

        if st.button("New conversation", use_container_width=True):
            st.session_state.chat_history = []
            st.session_state.pending_query = None
            st.rerun()

        st.caption("Nexora Secure Document Assistant")