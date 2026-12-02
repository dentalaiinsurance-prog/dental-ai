import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_flags(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-flags/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def add_flag(claim_id, flag_type, description, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "flag_type": flag_type,
        "description": description
    }
    r = requests.post(f"{API_BASE}/claim-flags/{claim_id}/add", headers=headers, json=payload)
    return r.status_code == 200


def remove_flag(flag_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/claim-flags/remove/{flag_id}", headers=headers)
    return r.status_code == 200


def claim_flags_page(token):
    st.title("Claim Flags")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Add Flag")

    flag_type = st.selectbox("Flag Type", ["priority", "issue", "alert"])
    description = st.text_area("Description")

    if st.button("Add Flag"):
        if add_flag(claim_id, flag_type, description, token):
            st.success("Flag added successfully.")
        else:
            st.error("Failed to add flag.")

    st.subheader("Existing Flags")

    flags = get_flags(claim_id, token)

    if flags is None or len(flags) == 0:
        st.info("No flags found for this claim.")
        return

    for flag in flags:
        with st.expander(f"{flag['timestamp']} — {flag['flag_type'].capitalize()}"):
            st.write(f"**Added By:** {flag.get('user_name', 'N/A')}")
            st.write(f"**Description:** {flag['description']}")

            if st.button(f"Remove Flag {flag['id']}", key=f"remove_{flag['id']}"):
                if remove_flag(flag["id"], token):
                    st.success("Flag removed.")
                else:
                    st.error("Failed to remove flag.")
