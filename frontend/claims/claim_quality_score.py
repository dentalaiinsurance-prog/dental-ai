import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_quality_score(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-quality-score/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def claim_quality_score_page(token):
    st.title("Claim Quality Score")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    score_data = get_quality_score(claim_id, token)

    if score_data is None:
        st.error("No quality score available for this claim.")
        return

    st.subheader("Overall Score")
    st.metric("Quality Score", score_data["score"])

    st.subheader("Score Breakdown")

    breakdown = score_data["breakdown"]

    for key, value in breakdown.items():
        label = key.replace("_", " ").title()
        with st.expander(label):
            if value >= 0:
                st.success(f"+{value} points")
            else:
                st.error(f"{value} points")
