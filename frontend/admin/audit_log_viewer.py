import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_audit_logs(token, user=None, action=None, date=None):
    headers = {"Authorization": f"Bearer {token}"}
    params = {}

    if user:
        params["user"] = user
    if action:
        params["action"] = action
    if date:
        params["date"] = date

    r = requests.get(f"{API_BASE}/admin/audit-logs", headers=headers, params=params)
    if r.status_code != 200:
        return None
    return r.json()


def audit_log_viewer_page(token):
    st.title("Admin — Audit Log Viewer")

    st.subheader("Filters")

    user_filter = st.text_input("Filter by User (optional)")
    action_filter = st.text_input("Filter by Action (optional)")
    date_filter = st.date_input("Filter by Date (optional)", value=None)

    date_str = date_filter.strftime("%Y-%m-%d") if date_filter else None

    if st.button("Apply Filters"):
        logs = get_audit_logs(token, user_filter, action_filter, date_str)
    else:
        logs = get_audit_logs(token)

    st.subheader("Audit Logs")

    if logs is None or len(logs) == 0:
        st.info("No audit logs found.")
        return

    for log in logs:
        with st.expander(f"{log['timestamp']} — {log['action']}"):
            st.write(f"**User:** {log.get('user_name', 'N/A')}")
            st.write(f"**Action:** {log['action']}")
            st.write(f"**IP Address:** {log.get('ip_address', 'N/A')}")
            st.write(f"**Details:** {log.get('details', 'No details available')}")
