import streamlit as st
import requests
import pandas as pd
import base64

API_BASE = "http://localhost:8000"


def check_access(document_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/check_access/{document_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def record_access(document_id, action, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"document_id": document_id, "action": action}
    requests.post(f"{API_BASE}/documents/record_access", headers=headers, json=payload)


def get_access_log(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/access_log", headers=headers)
    return r.json() if r.status_code == 200 else None


def secure_file_access_audit_page(token):
    st.title("🔒 Secure File Access & Audit")

    # -------------------------
    # Access Log Viewer
    # -------------------------
    st.subheader("Access Log")

    logs = get_access_log(token)
    if logs is None:
        st.error("Unable to load access logs.")
        return

    df = pd.DataFrame(logs)
    st.dataframe(df, use_container_width=True)

    st.write("---")

    # -------------------------
    # Secure Document Access
    # -------------------------
    st.subheader("Secure Document Viewer")

    document_id = st.text_input("Enter Document ID")

    if document_id:
        access = check_access(document_id, token)

        if access is None:
            st.error("Unable to check access.")
            return

        if not access["allowed"]:
            st.error("Access denied — insufficient permissions.")
            return

        st.success("Access granted.")

        # Record access event
        record_access(document_id, "view", token)

        st.write("### Document Metadata")
        st.write(f"**Filename:** {access['filename']}")
        st.write(f"**Type:** {access['content_type']}")
        st.write(f"**Uploaded:** {access['timestamp']}")
        st.write(f"**Uploaded By:** {access.get('uploader', 'N/A')}")
        st.write(f"**Tags:** {', '.join(access.get('tags', []))}")

        st.write("---")

        # Document preview
        st.write("### Preview")

        if access["content_type"] == "application/pdf":
            st.download_button(
                "Download PDF",
                base64.b64decode(access["base64"]),
                file_name=access["filename"],
                mime="application/pdf"
            )
            record_access(document_id, "download", token)
            st.info("PDF preview not supported — download to view.")
        else:
            st.image(base64.b64decode(access["base64"]), use_column_width=True)
            record_access(document_id, "view_image", token)
