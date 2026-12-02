import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def test_connection(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/clearinghouse/test_connection", headers=headers)
    return r.json() if r.status_code == 200 else None


def send_claim(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/clearinghouse/send_claim", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def get_status(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/clearinghouse/status/{claim_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/clearinghouse/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def clearinghouse_integration_page(token):
    st.title("🌐 Clearinghouse Integration")

    # -------------------------
    # Test Connection
    # -------------------------
    st.subheader("Connection Status")

    status = test_connection(token)
    if status:
        st.success(f"Connected to Clearinghouse: {status['message']}")
    else:
        st.error("Unable to connect to clearinghouse.")

    st.write("---")

    # -------------------------
    # Send Claim
    # -------------------------
    st.subheader("Send Claim to Clearinghouse")

    claim_id = st.text_input("Claim ID")
    provider_npi = st.text_input("Provider NPI")
    payer_id = st.text_input("Payer ID")

    if st.button("Send Claim"):
        payload = {
            "claim_id": claim_id,
            "provider_npi": provider_npi,
            "payer_id": payer_id
        }
        result = send_claim(payload, token)
        if result:
            st.success(f"Claim sent successfully: {result['status']}")
        else:
            st.error("Failed to send claim.")

    st.write("---")

    # -------------------------
    # Claim Status
    # -------------------------
    st.subheader("Check Claim Status")

    status_claim_id = st.text_input("Check Status for Claim ID")

    if status_claim_id:
        result = get_status(status_claim_id, token)
        if result:
            st.write(f"**Status:** {result['status']}")
            st.write(f"**Message:** {result['message']}")
            st.write(f"**Timestamp:** {result['timestamp']}")
        else:
            st.error("Unable to retrieve claim status.")

    st.write("---")

    # -------------------------
    # Integration Logs
    # -------------------------
    st.subheader("Integration Logs")

    logs = get_logs(token)
    if logs:
        for log in logs:
            with st.expander(f"{log['timestamp']} — {log['event']}"):
                st.write(log["details"])
    else:
        st.info("No logs available.")
