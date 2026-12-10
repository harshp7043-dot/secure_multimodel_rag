import streamlit as st

CSS = """
<style>
.stApp { background-color: #0e1117; }
[data-testid="stSidebar"] { background-color: #151922; }
.main-title { font-size: 32px; font-weight: 700; color: #ffffff; }
.sub-title { color: #9ca3af; font-size: 14px; }
.user-card {
    background-color: #202938;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 15px;
}
.login-title { text-align: center; font-size: 32px; font-weight: bold; }
</style>
"""


def apply_styles():
    st.markdown(CSS, unsafe_allow_html=True)