import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_status_history(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-status-history/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def claim_status_history_page(token):
    st.title("Claim Status History")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    history = get_status_history(claim_id, token)

    if history is None or len(history) == 0:
        st.error("No status history found for this claim.")
        return

    st.subheader("Status Changes")

    for item in history:
        with st.expander(f"{item['timestamp']} — {item['status']}"):
            st.write(f"**Changed By:** {item.get('user_name', 'N/A')}")
            st.write(f"**Previous Status:** {item.get('previous_status', 'N/A')}")
            st.write(f"**New Status:** {item.get('status', 'N/A')}")
            st.write("**Metadata:**")
            st.json(item.get("metadata", {}))
