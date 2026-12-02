import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_communications(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-communications/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_communication(claim_id, comm_type, notes, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "comm_type": comm_type,
        "notes": notes
    }
    r = requests.post(f"{API_BASE}/claim-communications/{claim_id}/add", headers=headers, json=payload)
    return r.status_code == 200


def claim_communications_page(token):
    st.title("Claim Communications")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Log Communication")

    comm_type = st.selectbox("Communication Type", ["call", "email", "portal"])
    notes = st.text_area("Notes")

    if st.button("Log Communication"):
        if add_communication(claim_id, comm_type, notes, token):
            st.success("Communication logged successfully.")
        else:
            st.error("Failed to log communication.")

    st.subheader("Communication History")

    communications = get_communications(claim_id, token)

    if communications is None or len(communications) == 0:
        st.info("No communications found for this claim.")
        return

    for comm in communications:
        with st.expander(f"{comm['timestamp']} — {comm['comm_type'].capitalize()}"):
            st.write(f"**Logged By:** {comm.get('user_name', 'N/A')}")
            st.write(f"**Notes:** {comm['notes']}")
