import streamlit as st
import requests
import json

API_BASE = "http://localhost:8000"


def test_connection(system_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/external/test_connection?system_id={system_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def register_system(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/external/register_system", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def run_sync(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/external/sync", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def get_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/external/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def external_system_sync_page(token):
    st.title("🔄 External System Sync")

    # -------------------------
    # Register External System
    # -------------------------
    st.subheader("Register External System")

    system_name = st.text_input("System Name (e.g., Dentrix, OpenDental, Eaglesoft)")
    api_url = st.text_input("API Base URL")
    api_key = st.text_input("API Key")
    sync_types = st.multiselect(
        "Sync Types",
        ["patients", "providers", "claims", "payments", "documents", "tasks", "analytics"],
        default=["patients", "claims"]
    )

    if st.button("Register System"):
        payload = {
            "system_name": system_name,
            "api_url": api_url,
            "api_key": api_key,
            "sync_types": sync_types
        }
        result = register_system(payload, token)
        if result:
            st.success(f"System registered: {result['status']}")
        else:
            st.error("Failed to register system.")

    st.write("---")

    # -------------------------
    # Test Connection
    # -------------------------
    st.subheader("Test External System Connection")

    system_id = st.text_input("System ID")

    if system_id and st.button("Test Connection"):
        result = test_connection(system_id, token)
        if result:
            st.success(f"Connected: {result['message']}")
        else:
            st.error("Unable to connect to external system.")

    st.write("---")

    # -------------------------
    # Run Sync
    # -------------------------
    st.subheader("Run Sync")

    sync_payload = st.text_area("Sync Payload (JSON)")

    if st.button("Run Sync Now"):
        try:
            parsed = json.loads(sync_payload)
        except:
            st.error("Invalid JSON.")
            return

        result = run_sync(parsed, token)
        if result:
            st.success("Sync completed successfully.")
            st.json(result)
        else:
            st.error("Sync failed.")

    st.write("---")

    # -------------------------
    # Sync Logs
    # -------------------------
    st.subheader("Sync Logs")

    logs = get_logs(token)
    if logs:
        for log in logs:
            with st.expander(f"{log['timestamp']} — {log['system_name']}"):
                st.write(f"**Event:** {log['event']}")
                st.write(f"**Status:** {log['status']}")
                st.write("**Payload:**")
                st.json(log["payload"])
    else:
        st.info("No sync logs available.")
