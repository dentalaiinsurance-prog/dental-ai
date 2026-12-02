import streamlit as st

def require_login():
    if "token" not in st.session_state:
        st.error("You must log in first.")
        st.stop()
    return st.session_state["token"], st.session_state.get("role")

def require_roles(allowed_roles):
    role = st.session_state.get("role")
    if role not in allowed_roles:
        st.error("You do not have permission to view this page.")
        st.stop()
