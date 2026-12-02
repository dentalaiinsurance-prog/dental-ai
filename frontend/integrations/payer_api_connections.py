import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def test_connection(payer_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/payer/test_connection/{payer_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_claim_status(payer_id, claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(
        f"{API_BASE}/integrations/payer/status/{payer_id}/{claim_id}",
        headers=headers
    )
    return r.json() if r.status_code == 200 else None


def get_eligibility(payer_id, patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(
        f"{API_BASE}/integrations/payer/eligibility/{payer_id}/{patient_id}",
        headers=headers
    )
    return r.json() if r.status_code == 200 else None


def get_benefits(payer_id, patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(
        f"{API_BASE}/integrations/payer/benefits/{payer_id}/{patient_id}",
        headers=headers
    )
    return r.json() if r.status_code == 200 else None


def send_claim(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/payer/send_claim", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def get_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/payer/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def payer_api_connections_page(token):
    st.title("🔌 Real‑Time Payer API Connections")

    # -------------------------
    # Test Connection
    # -------------------------
    st.subheader("Test Payer API Connection")

    payer_id = st.text_input("Payer ID")

    if payer_id and st.button("Test Connection"):
        result = test_connection(payer_id, token)
        if result:
            st.success(f"Connected: {result['message']}")
        else:
            st.error("Unable to connect to payer API.")

    st.write("---")

    # -------------------------
    # Claim Status
    # -------------------------
    st.subheader("Real‑Time Claim Status")

    claim_id = st.text_input("Claim ID for Status Check")

    if payer_id and claim_id and st.button("Check Claim Status"):
        result = get_claim_status(payer_id, claim_id, token)
        if result:
            st.write(f"**Status:** {result['status']}")
            st.write(f"**Message:** {result['message']}")
            st.write(f"**Timestamp:** {result['timestamp']}")
        else:
            st.error("Unable to retrieve claim status.")

    st.write("---")

    # -------------------------
    # Eligibility Check
    # -------------------------
    st.subheader("Real‑Time Eligibility Check")

    patient_id = st.text_input("Patient ID for Eligibility")

    if payer_id and patient_id and st.button("Check Eligibility"):
        result = get_eligibility(payer_id, patient_id, token)
        if result:
            st.write(f"**Eligible:** {result['eligible']}")
            st.write(f"**Plan:** {result['plan']}")
            st.write(f"**Coverage:** {result['coverage']}")
        else:
            st.error("Unable to retrieve eligibility.")

    st.write("---")

    # -------------------------
    # Benefits Check
    # -------------------------
    st.subheader("Real‑Time Benefits Verification")

    if payer_id and patient_id and st.button("Check Benefits"):
        result = get_benefits(payer_id, patient_id, token)
        if result:
            st.write(f"**Annual Max:** {result['annual_max']}")
            st.write(f"**Remaining:** {result['remaining']}")
            st.write(f"**Used:** {result['used']}")
            st.write(f"**Breakdown:**")
            st.json(result["breakdown"])
        else:
            st.error("Unable to retrieve benefits.")

    st.write("---")

    # -------------------------
    # Real‑Time Claim Submission
    # -------------------------
    st.subheader("Real‑Time Claim Submission")

    provider_npi = st.text_input("Provider NPI")

    if payer_id and claim_id and provider_npi and st.button("Send Claim"):
        payload = {
            "payer_id": payer_id,
            "claim_id": claim_id,
            "provider_npi": provider_npi
        }
        result = send_claim(payload, token)
        if result:
            st.success(f"Claim submitted: {result['status']}")
        else:
            st.error("Failed to submit claim.")

    st.write("---")

    # -------------------------
    # API Logs
    # -------------------------
    st.subheader("Payer API Logs")

    logs = get_logs(token)
    if logs:
        for log in logs:
            with st.expander(f"{log['timestamp']} — {log['event']}"):
                st.write(log["details"])
    else:
        st.info("No logs available.")
