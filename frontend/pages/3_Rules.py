import streamlit as st
from api import api_post

st.title("📘 Claim Rules Engine")

if "token" not in st.session_state:
    st.error("You must log in first.")
    st.stop()

claim_json = st.text_area("Claim JSON")

if st.button("Run Rules"):
    try:
        claim = eval(claim_json)
        result = api_post("/rules/claim", claim)
        st.json(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")
