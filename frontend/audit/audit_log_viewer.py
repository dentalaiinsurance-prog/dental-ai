import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_audit_logs(filters, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/audit/logs", json=filters, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_audit_summary(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/audit/summary", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def audit_log_viewer_page(token):
    st.title("🔐 Enterprise Audit Log System")

    st.subheader("Audit Summary")

    summary = get_audit_summary(token)
    if summary:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Logs", summary.get("total_logs", 0))
        col2.metric("Last 24 Hours", summary.get("last_24h", 0))
        col3.metric("Last 7 Days", summary.get("last_7d", 0))

    st.write("---")

    st.subheader("Audit Log Filters")

    staff = st.text_input("Staff Name (optional)")
    action_type = st.selectbox(
        "Action Type",
        ["Any", "Login", "Logout", "Claim Update", "Payment", "Pre‑Auth", "Appeal", "AI Action", "Inventory", "Settings Change"]
    )
    patient_id = st.text_input("Patient ID (optional)")
    claim_id = st.text_input("Claim ID (optional)")
    date_from = st.date_input("From Date")
    date_to = st.date_input("To Date")

    if st.button("Load Audit Logs"):
        filters = {
            "staff": staff or None,
            "action_type": action_type if action_type != "Any" else None,
            "patient_id": patient_id or None,
            "claim_id": claim_id or None,
            "date_from": str(date_from),
            "date_to": str(date_to)
        }

        with st.spinner("Loading audit logs..."):
            logs = get_audit_logs(filters, token)

        if logs is None:
            st.error("Failed to load audit logs.")
            return

        st.subheader("Audit Log Results")

        df_logs = pd.DataFrame(logs)
        st.dataframe(df_logs, use_container_width=True)

    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
