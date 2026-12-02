import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_claim_status(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/status/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def claim_status_tracking_page(token):
    st.title("📌 Claim Status Tracking")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    claim = get_claim_status(claim_id, token)

    if claim is None:
        st.error("Claim not found.")
        return

    # -------------------------
    # Claim Overview
    # -------------------------
    st.subheader("Claim Overview")
    st.write(f"**Patient:** {claim['patient_name']}")
    st.write(f"**Provider:** {claim['provider_name']}")
    st.write(f"**Payer:** {claim['payer_name']}")
    st.write(f"**Current Status:** {claim['current_status']}")
    st.write(f"**Created At:** {claim['created_at']}")

    st.write("---")

    # -------------------------
    # Procedures
    # -------------------------
    st.subheader("Procedures")
    for p in claim["procedures"]:
        st.write(f"- {p['code']} — ${p['fee']}")

    st.write("---")

    # -------------------------
    # Payer Responses
    # -------------------------
    st.subheader("🏦 Payer Responses")

    payer_responses = claim.get("payer_responses", [])

    if len(payer_responses) == 0:
        st.info("No payer responses yet.")
    else:
        for resp in payer_responses:
            with st.expander(f"{resp['timestamp']} — {resp['type']}"):
                st.write(f"**Message:** {resp['message']}")
                st.write(f"**Code:** {resp.get('code', 'N/A')}")

    st.write("---")

    # -------------------------
    # Automation Actions
    # -------------------------
    st.subheader("🤖 Automation Actions")

    automation_actions = claim.get("automation_actions", [])

    if len(automation_actions) == 0:
        st.info("No automation actions yet.")
    else:
        for act in automation_actions:
            with st.expander(f"{act['timestamp']} — {act['action']}"):
                st.write(f"**Details:** {act['details']}")

    st.write("---")

    # -------------------------
    # Status History
    # -------------------------
    st.subheader("📘 Status History")

    status_history = claim.get("status_history", [])

    if len(status_history) == 0:
        st.info("No status history available.")
    else:
        for hist in status_history:
            st.write(f"- {hist['timestamp']} — {hist['status']}")
