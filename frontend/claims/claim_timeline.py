import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_claim_timeline(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim/history?claim_id=" + claim_id, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# TIMELINE EVENT CARD
# -------------------------
def timeline_event_card(idx, event):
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

# -------------------------
# MAIN PAGE
# -------------------------
def claim_timeline_page(token):
    st.title("📊 Claim Timeline")

    # If user clicked from Claim Overview
    if "claim" in st.session_state:
        claim_id = st.session_state["claim"].get("id", "")
    else:
        claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    timeline = get_claim_timeline(claim_id, token)

    if timeline is None:
        st.error("Timeline not found or claim has no history.")
        return

    if len(timeline) == 0:
        st.info("No timeline events recorded for this claim.")
        return

    st.subheader("Timeline Events")

    for idx, event in enumerate(timeline, start=1):
        timeline_event_card(idx, event)

    # Navigation back
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "claim_overview"
