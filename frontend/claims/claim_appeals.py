import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_appeals(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-appeals/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def submit_appeal(claim_id, reason, notes, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "reason": reason,
        "notes": notes
    }
    r = requests.post(f"{API_BASE}/claim-appeals/{claim_id}/submit", headers=headers, json=payload)
    return r.status_code == 200


def claim_appeals_page(token):
    st.title("Claim Appeals")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Submit Appeal")

    reason = st.text_input("Appeal Reason")
    notes = st.text_area("Appeal Notes")

    if st.button("Submit Appeal"):
        if submit_appeal(claim_id, reason, notes, token):
            st.success("Appeal submitted successfully.")
        else:
            st.error("Failed to submit appeal.")

    st.subheader("Appeal History")

    appeals = get_appeals(claim_id, token)

    if appeals is None or len(appeals) == 0:
        st.info("No appeals found for this claim.")
        return

    for appeal in appeals:
        with st.expander(f"{appeal['timestamp']} — Appeal #{appeal['id']}"):
            st.write(f"**Submitted By:** {appeal.get('user_name', 'N/A')}")
            st.write(f"**Reason:** {appeal['reason']}")
            st.write(f"**Notes:** {appeal['notes']}")
            st.write(f"**Status:** {appeal.get('status', 'submitted')}")
