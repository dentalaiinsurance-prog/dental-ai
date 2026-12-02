import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def upload_era(file, token):
    headers = {"Authorization": f"Bearer {token}"}
    encoded = base64.b64encode(file.read()).decode("utf-8")
    payload = {"filename": file.name, "base64": encoded}
    r = requests.post(f"{API_BASE}/integrations/era/upload", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def upload_eob(file, token):
    headers = {"Authorization": f"Bearer {token}"}
    encoded = base64.b64encode(file.read()).decode("utf-8")
    payload = {"filename": file.name, "base64": encoded}
    r = requests.post(f"{API_BASE}/integrations/eob/upload", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def get_era_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/era/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_eob_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/eob/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def era_eob_ingestion_page(token):
    st.title("📥 ERA/EOB Ingestion")

    # -------------------------
    # ERA Upload
    # -------------------------
    st.subheader("Upload ERA (835)")

    era_file = st.file_uploader("Upload ERA File", type=["txt", "835", "edi"])
    if era_file and st.button("Process ERA"):
        result = upload_era(era_file, token)
        if result:
            st.success(f"ERA processed: {result['status']}")
            st.write(f"Linked Claim: {result.get('claim_id', 'N/A')}")
            st.write(f"Payments Posted: {result.get('payments_posted', 0)}")
            st.write(f"Denials Found: {result.get('denials_found', 0)}")
        else:
            st.error("Failed to process ERA.")

    st.write("---")

    # -------------------------
    # EOB Upload
    # -------------------------
    st.subheader("Upload EOB (PDF)")

    eob_file = st.file_uploader("Upload EOB PDF", type=["pdf"])
    if eob_file and st.button("Process EOB"):
        result = upload_eob(eob_file, token)
        if result:
            st.success(f"EOB processed: {result['status']}")
            st.write(f"Linked Claim: {result.get('claim_id', 'N/A')}")
            st.write(f"Denials Found: {result.get('denials_found', 0)}")
            st.write(f"Adjustments Found: {result.get('adjustments_found', 0)}")
        else:
            st.error("Failed to process EOB.")

    st.write("---")

    # -------------------------
    # ERA Logs
    # -------------------------
    st.subheader("ERA Ingestion Logs")

    era_logs = get_era_logs(token)
    if era_logs:
        for log in era_logs:
            with st.expander(f"{log['timestamp']} — {log['event']}"):
                st.write(log["details"])
    else:
        st.info("No ERA logs available.")

    st.write("---")

    # -------------------------
    # EOB Logs
    # -------------------------
    st.subheader("EOB Ingestion Logs")

    eob_logs = get_eob_logs(token)
    if eob_logs:
        for log in eob_logs:
            with st.expander(f"{log['timestamp']} — {log['event']}"):
                st.write(log["details"])
    else:
        st.info("No EOB logs available.")
