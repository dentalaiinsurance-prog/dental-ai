import streamlit as st
import requests
import datetime

API_BASE = "http://localhost:8000"


def get_provider_credentials(provider_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/provider-credentialing/{provider_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def upload_credential(provider_id, name, expiration, file_bytes, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {
        "file": ("credential.pdf", file_bytes, "application/pdf")
    }
    data = {
        "name": name,
        "expiration": expiration
    }
    r = requests.post(
        f"{API_BASE}/admin/provider-credentialing/{provider_id}/upload",
        headers=headers,
        files=files,
        data=data
    )
    return r.status_code == 200


def verify_credential(credential_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/provider-credentialing/verify/{credential_id}", headers=headers)
    return r.status_code == 200


def provider_credentialing_page(token):
    st.title("Admin — Provider Credentialing")

    provider_id = st.text_input("Provider ID")

    if not provider_id:
        return

    st.subheader("Upload Credential")

    name = st.text_input("Credential Name")
    expiration = st.date_input("Expiration Date", datetime.date.today()).strftime("%Y-%m-%d")
    file = st.file_uploader("Upload Credential Document (PDF)", type=["pdf"])

    if st.button("Upload Credential"):
        if file is None:
            st.error("Please upload a PDF file.")
        else:
            if upload_credential(provider_id, name, expiration, file.read(), token):
                st.success("Credential uploaded successfully.")
            else:
                st.error("Failed to upload credential.")

    st.subheader("Existing Credentials")

    credentials = get_provider_credentials(provider_id, token)

    if credentials is None or len(credentials) == 0:
        st.info("No credentials found for this provider.")
        return

    for cred in credentials:
        status_label = "Verified" if cred["verified"] else "Unverified"
        with st.expander(f"{cred['name']} — {status_label} — Expires {cred['expiration']}"):
            st.write(f"**Uploaded At:** {cred['uploaded_at']}")
            st.write(f"**File:** {cred.get('file_name', 'N/A')}")

            if not cred["verified"]:
                if st.button(f"Verify Credential (ID {cred['id']})", key=f"verify_{cred['id']}"):
                    if verify_credential(cred["id"], token):
                        st.success("Credential verified.")
                    else:
                        st.error("Failed to verify credential.")
