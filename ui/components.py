import base64

import streamlit as st


def render_login_message():
    st.markdown('<div class="login-title">🔐 Nexora</div>', unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center;color:#9ca3af'>"
        "Secure Multimodal Document Assistant</p>",
        unsafe_allow_html=True,
    )
    st.info(
        "You can ask questions about public company information "
        "without signing in. Sign in when additional access is required."
    )


def render_header():
    st.markdown('<div class="main-title">Nexora AI Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">'
        "Ask questions about company documents using text and image retrieval."
        "</div>",
        unsafe_allow_html=True,
    )
    st.divider()


def display_answer(result, rag):
    st.markdown(result["answer"])

    if result.get("documents"):
        with st.expander("📄 Sources"):
            for doc in result["documents"]:
                st.markdown(f"**Page {doc.metadata['page'] + 1}**")
                st.caption(doc.page_content[:350])

    if result.get("image_ids"):
        with st.expander("🖼️ Retrieved images"):
            for image_id in result["image_ids"]:
                image_bytes = rag["image_store"][image_id]
                st.image(
                    base64.b64decode(image_bytes),
                    caption=image_id,
                    use_container_width=True,
                )
