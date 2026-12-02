import streamlit as st
from api import api_post, api_get

st.set_page_config(page_title="Claim Submission")

st.title("📨 Claim Submission")

# Require login
if "token" not in st.session_state:
    st.error("You must log in first.")
    st.stop()

st.subheader("Claim JSON")
claim_json = st.text_area("Paste Claim JSON here")

if st.button("Submit Claim"):
    try:
        payload = {"claim": eval(claim_json)}
        result = api_post("/submit/claim", payload)
        st.success("Claim submitted!")
        st.json(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")

st.subheader("Submission History")
history = api_get("/submit/claim/all")
st.json(history)
