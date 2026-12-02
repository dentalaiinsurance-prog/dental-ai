import streamlit as st
from api import api_post

st.set_page_config(page_title="Documentation Detector")

st.title("📚 Documentation Detector")

# Require login
if "token" not in st.session_state:
    st.error("You must log in first.")
    st.stop()

st.subheader("Claim JSON")
claim_json = st.text_area("Paste Claim JSON here")

st.subheader("Clinical Notes JSON")
clinical_json = st.text_area("Paste Clinical Notes JSON here")

if st.button("Check Documentation"):
    try:
        payload = {
            "claim": eval(claim_json),
            "clinical": eval(clinical_json)
        }
        result = api_post("/documentation/check", payload)
        st.json(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")
