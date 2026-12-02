import streamlit as st
from api import api_post, api_get

st.set_page_config(page_title="Payer Response Tracking")

st.title("📬 Payer Response Tracking")

# Require login
if "token" not in st.session_state:
    st.error("You must log in first.")
    st.stop()

submission_id = st.text_input("Submission ID")

st.subheader("Claim JSON")
claim_json = st.text_area("Paste Claim JSON here")

st.subheader("Response JSON")
response_json = st.text_area("Paste Payer Response JSON here")

if st.button("Record Response"):
    try:
        payload = {
            "submission_id": submission_id,
            "claim": eval(claim_json),
            "response": eval(response_json)
        }
        result = api_post("/payer/response", payload)
        st.success("Response recorded!")
        st.json(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")

st.subheader("All Responses")
responses = api_get("/payer/responses")
st.json(responses)
