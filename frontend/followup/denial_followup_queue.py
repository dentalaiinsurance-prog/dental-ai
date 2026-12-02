import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_followup_queue(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/followup/queue", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def update_followup(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/followup/update", headers=headers, json=payload)
    return r.status_code == 200


def denial_followup_queue_page(token):
    st.title("📬 Denial & Follow‑Up Queue")

    items = get_followup_queue(token)

    if items is None or len(items) == 0:
        st.info("No follow‑up items right now.")
        return

    for item in items:
        with st.expander(
            f"Claim {item['claim_id']} — {item['status']} — Due {item['due_date']}"
        ):
            st.write(f"**Claim ID:** {item['claim_id']}")
            st.write(f"**Patient:** {item['patient_name']}")
            st.write(f"**Payer:** {item['payer_name']}")
            st.write(f"**Reason:** {item['reason']}")
            st.write(f"**Current Status:** {item['status']}")
            st.write(f"**Due Date:** {item['due_date']}")
            st.write(f"**Owner:** {item.get('owner', 'Unassigned')}")

            st.write("### Payer Message")
            st.write(item.get("payer_message", "No message provided."))

            st.write("---")
            st.write("### Update Follow‑Up")

            new_status = st.selectbox(
                f"New Status for {item['claim_id']}",
                ["pending", "in_progress", "resolved", "appeal_needed", "rebill_needed"],
                key=f"status_{item['claim_id']}"
            )
            new_owner = st.text_input(
                f"Assign Owner for {item['claim_id']}",
                value=item.get("owner", ""),
                key=f"owner_{item['claim_id']}"
            )
            note = st.text_input(
                f"Update Note for {item['claim_id']}",
                key=f"note_{item['claim_id']}"
            )

            if st.button(f"Save Update {item['claim_id']}", key=f"save_{item['claim_id']}"):
                payload = {
                    "claim_id": item["claim_id"],
                    "status": new_status,
                    "owner": new_owner,
                    "note": note,
                }
                if update_followup(payload, token):
                    st.success("Follow‑up updated.")
                else:
                    st.error("Failed to update follow‑up.")
