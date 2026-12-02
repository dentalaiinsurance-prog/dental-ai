import streamlit as st
import requests
from datetime import datetime

API_BASE = "http://localhost:8000"


def get_slas(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-sla/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def get_overdue_slas(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claim-sla/{claim_id}/overdue", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_sla(claim_id, sla_type, due_date, description, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "sla_type": sla_type,
        "due_date": due_date,
        "description": description
    }
    r = requests.post(f"{API_BASE}/claim-sla/{claim_id}/create", headers=headers, json=payload)
    return r.status_code == 200


def complete_sla(sla_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/claim-sla/complete/{sla_id}", headers=headers)
    return r.status_code == 200


def claim_sla_page(token):
    st.title("Claim SLA Tracking")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Create SLA")

    sla_type = st.selectbox(
        "SLA Type",
        ["insurance_response", "appeal_deadline", "followup_deadline", "internal_review"]
    )
    due_date = st.date_input("Due Date", datetime.now()).strftime("%Y-%m-%d")
    description = st.text_area("Description")

    if st.button("Create SLA"):
        if create_sla(claim_id, sla_type, due_date, description, token):
            st.success("SLA created successfully.")
        else:
            st.error("Failed to create SLA.")

    st.subheader("Existing SLAs")

    slas = get_slas(claim_id, token)

    if slas is None or len(slas) == 0:
        st.info("No SLAs found for this claim.")
    else:
        for sla in slas:
            status_label = "Completed" if sla["status"] == "completed" else "Open"
            with st.expander(f"{sla['sla_type']} — {status_label} — Due {sla['due_date']}"):
                st.write(f"**Created By:** {sla.get('created_by_name', 'N/A')}")
                st.write(f"**Description:** {sla['description']}")
                st.write(f"**Created At:** {sla['created_at']}")

                if sla["status"] != "completed":
                    if st.button(f"Mark Complete (SLA {sla['id']})", key=f"complete_{sla['id']}"):
                        if complete_sla(sla["id"], token):
                            st.success("SLA marked as completed.")
                        else:
                            st.error("Failed to complete SLA.")

    st.subheader("Overdue SLAs")

    overdue = get_overdue_slas(claim_id, token)

    if overdue is None or len(overdue) == 0:
        st.info("No overdue SLAs.")
    else:
        for sla in overdue:
            with st.expander(f"OVERDUE — {sla['sla_type']} — Due {sla['due_date']}"):
                st.write(f"**Created By:** {sla.get('created_by_name', 'N/A')}")
                st.write(f"**Description:** {sla['description']}")
                st.write(f"**Created At:** {sla['created_at']}")
