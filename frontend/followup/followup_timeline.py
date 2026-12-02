import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_followup_timeline(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/followup/timeline/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_followup_note(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/followup/add_note", headers=headers, json=payload)
    return r.status_code == 200


def update_followup_status(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/followup/update_status", headers=headers, json=payload)
    return r.status_code == 200


def followup_timeline_page(token):
    st.title("📅 Follow‑Up Tracking Timeline")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    timeline = get_followup_timeline(claim_id, token)

    if timeline is None:
        st.error("No follow‑up timeline found.")
        return

    # -------------------------
    # Claim Overview
    # -------------------------
    st.subheader("Claim Overview")
    st.write(f"**Claim ID:** {timeline['claim_id']}")
    st.write(f"**Patient:** {timeline['patient_name']}")
    st.write(f"**Payer:** {timeline['payer_name']}")
    st.write(f"**Current Status:** {timeline['current_status']}")
    st.write(f"**Assigned To:** {timeline.get('owner', 'Unassigned')}")

    st.write("---")

    # -------------------------
    # Timeline Events
    # -------------------------
    st.subheader("📘 Timeline Events")

    for event in timeline["events"]:
        with st.expander(f"{event['timestamp']} — {event['type']}"):
            st.write(f"**Type:** {event['type']}")
            st.write(f"**Message:** {event['message']}")
            st.write(f"**Actor:** {event.get('actor', 'System')}")
            st.write(f"**Status:** {event.get('status', 'N/A')}")

            if "details" in event:
                st.write("### Details")
                st.write(event["details"])

    st.write("---")

    # -------------------------
    # Add Follow‑Up Note
    # -------------------------
    st.subheader("Add Follow‑Up Note")

    note_text = st.text_area("Note", height=150)

    if st.button("Add Note"):
        payload = {
            "claim_id": claim_id,
            "note": note_text
        }
        if add_followup_note(payload, token):
            st.success("Note added to timeline.")
        else:
            st.error("Failed to add note.")

    st.write("---")

    # -------------------------
    # Update Follow‑Up Status
    # -------------------------
    st.subheader("Update Follow‑Up Status")

    new_status = st.selectbox(
        "New Status",
        ["pending", "in_progress", "resolved", "appeal_submitted", "rebill_submitted"]
    )

    status_note = st.text_input("Status Update Note")

    if st.button("Update Status"):
        payload = {
            "claim_id": claim_id,
            "status": new_status,
            "note": status_note
        }
        if update_followup_status(payload, token):
            st.success("Status updated.")
        else:
            st.error("Failed to update status.")
