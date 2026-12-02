import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000"

def get_claim_history(claim_id, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    r = requests.get(f"{API_BASE}/claim/history?claim_id={claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def render():
    st.title("📊 Claim Timeline")

    claim_id = st.text_input("Enter Claim ID")

    if st.button("Load Timeline"):
        if not claim_id:
            st.error("Please enter a Claim ID.")
            return

        token = st.session_state.get("token")
        timeline = get_claim_history(claim_id, token)

        if timeline is None:
            st.error("Timeline not found or backend error.")
            return

        if len(timeline) == 0:
            st.info("No timeline events recorded for this claim.")
            return

        st.subheader("Timeline Events")

        for idx, event in enumerate(timeline, start=1):
            status = event.get("status", "Unknown")
            timestamp = event.get("timestamp", "Unknown")

            st.markdown(
                f"""
                <div style="
                    padding: 12px;
                    margin-bottom: 10px;
                    border-left: 6px solid #4A90E2;
                    background-color: #f0f8ff;
                    border-radius: 6px;
                ">
                    <strong>Step {idx}:</strong> {status}<br>
                    <small>{timestamp}</small>
                </div>
                """,
                unsafe_allow_html=True
            )
