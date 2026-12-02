import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"


def get_activity_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/activity/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def filter_logs(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/activity/filter", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def activity_logs_page(token):
    st.title("📜 Activity Logs")

    # -------------------------
    # Filters
    # -------------------------
    st.subheader("Filters")

    user_filter = st.text_input("User (optional)")
    module_filter = st.text_input("Module (optional)")
    action_filter = st.text_input("Action Type (optional)")
    date_from = st.date_input("Date From (optional)")
    date_to = st.date_input("Date To (optional)")

    if st.button("Apply Filters"):
        payload = {
            "user": user_filter or None,
            "module": module_filter or None,
            "action": action_filter or None,
            "date_from": str(date_from) if date_from else None,
            "date_to": str(date_to) if date_to else None
        }
        logs = filter_logs(payload, token)
    else:
        logs = get_activity_logs(token)

    if logs is None:
        st.error("Unable to load activity logs.")
        return

    st.write("---")

    # -------------------------
    # Display Logs
    # -------------------------
    st.subheader("Activity Log Entries")

    for log in logs:
        with st.expander(f"{log['timestamp']} — {log['user']} — {log['action']}"):
            st.write(f"**User:** {log['user']}")
            st.write(f"**Action:** {log['action']}")
            st.write(f"**Module:** {log['module']}")
            st.write(f"**Timestamp:** {log['timestamp']}")

            if log.get("claim_id"):
                st.write(f"**Claim ID:** {log['claim_id']}")

            if log.get("patient_id"):
                st.write(f"**Patient ID:** {log['patient_id']}")

            if log.get("old_value") or log.get("new_value"):
                st.write("### Change Details")
                st.write(f"**Old Value:** {log.get('old_value', 'N/A')}")
                st.write(f"**New Value:** {log.get('new_value', 'N/A')}")

            if log.get("ip"):
                st.write(f"**IP Address:** {log['ip']}")

            if log.get("device"):
                st.write(f"**Device:** {log['device']}")
