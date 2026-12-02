import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def get_attachments(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/attachments/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def upload_attachment(claim_id, filename, file_bytes, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {
        "file": (filename, file_bytes, "application/octet-stream")
    }
    r = requests.post(
        f"{API_BASE}/claims/attachments/{claim_id}/upload",
        headers=headers,
        files=files
    )
    return r.status_code == 200


def delete_attachment(attachment_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/claims/attachments/delete/{attachment_id}", headers=headers)
    return r.status_code == 200


def claim_attachments_page(token):
    st.title("📎 Claim Attachments")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Upload Attachment")

    file = st.file_uploader(
        "Upload File (PDF, JPG, PNG)",
        type=["pdf", "jpg", "jpeg", "png"]
    )

    if st.button("Upload Attachment"):
        if file is None:
            st.error("Please upload a file.")
        else:
            if upload_attachment(claim_id, file.name, file.read(), token):
                st.success("Attachment uploaded successfully.")
            else:
                st.error("Failed to upload attachment.")

    st.write("---")
    st.subheader("Existing Attachments")

    attachments = get_attachments(claim_id, token)

    if attachments is None or len(attachments) == 0:
        st.info("No attachments found.")
        return

    for att in attachments:
        with st.expander(f"{att['filename']} — {att['uploaded_at']}"):
            st.write(f"**Attachment ID:** {att['id']}")
            st.write(f"**Type:** {att['content_type']}")

            # Preview images inline
            if att["content_type"] in ["image/jpeg", "image/png"]:
                img_bytes = base64.b64decode(att["base64"])
                st.image(img_bytes)

            # Preview PDFs inline
            if att["content_type"] == "application/pdf":
                pdf_bytes = base64.b64decode(att["base64"])
                st.download_button(
                    "Download PDF",
                    pdf_bytes,
                    file_name=att["filename"],
                    mime="application/pdf"
                )

            if st.button(f"Delete Attachment {att['id']}", key=f"delete_{att['id']}"):
                if delete_attachment(att["id"], token):
                    st.success("Attachment deleted.")
                else:
                    st.error("Failed to delete attachment.")
