import streamlit as st
import requests
import json

API = "http://localhost:8000"

st.set_page_config(page_title="Payer Response Tracking", layout="wide")
st.title("📬 Payer Response Tracking")

# ---------------------------------------------------------
# Submit Payer Response
# ---------------------------------------------------------

st.header("Record Payer Response")

submission_id = st.text_input("Submission ID")
claim_json = st.text_area("Claim JSON")
response_json = st.text_area("Payer Response JSON")

if st.button("📥 Record Response"):
    try:
        payload = {
            "submission_id": submission_id,
            "claim": json.loads(claim_json),
            "response": json.loads(response_json)
        }
        result = requests.post(API + "/payer/response", json=payload).json()
        st.success(result)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")

# ---------------------------------------------------------
# View All Responses
# ---------------------------------------------------------

st.header("All Payer Responses")
all_responses = requests.get(API + "/payer/responses").json()
st.write(all_responses)

# ---------------------------------------------------------
# Filter by Claim
# ---------------------------------------------------------

st.header("Responses by Procedure Code")
proc = st.text_input("Procedure Code Filter")

if st.button("🔎 Search by Procedure Code"):
    result = requests.get(API + f"/payer/responses/claim/{proc}").json()
    st.write(result)

# ---------------------------------------------------------
# Filter by Submission ID
# ---------------------------------------------------------

st.header("Responses by Submission ID")
sub_id = st.text_input("Submission ID Filter")

if st.button("🔎 Search by Submission ID"):
    result = requests.get(API + f"/payer/responses/submission/{sub_id}").json()
    st.write(result)
