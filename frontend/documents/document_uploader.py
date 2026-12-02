import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def upload_document(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/documents/upload", headers=headers, json=payload)
    return r.status_code == 200


def list_documents(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/list/{claim_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def delete_document(doc_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/documents/delete", headers=headers, json={"document_id": doc_id})
    return r.status_code == 200


def document_uploader_page(token):
    st.title("📁 Document Storage & Attachment Uploader")

    # -------------------------
    # Upload Section
    # -------------------------
    st.subheader("Upload Document")

    claim_id = st.text_input("Claim ID (optional)")
    patient_id = st.text_input("Patient ID (optional)")

    doc_type = st.selectbox(
        "Document Type",
        [
            "EOB",
            "ERA",
            "X-Ray",
            "Chart Note",
            "Appeal Letter",
            "Corrected Claim",
            "Misc"
        ]
    )

    file = st.file_uploader(
        "Upload File",
        type=["pdf", "jpg", "jpeg", "png"]
    )

    if file and st.button("Upload Document"):
        encoded = base64.b64encode(file.read()).decode("utf-8")

        payload = {
            "filename": file.name,
            "content_type": file.type,
            "base64": encoded,
            "document_type": doc_type,
            "claim_id": claim_id or None,
            "patient_id": patient_id or None
        }

        if upload_document(payload, token):
            st.success("Document uploaded successfully.")
        else:
            st.error("Failed to upload document.")

    st.write("---")

    # -------------------------
    # Document List
    # -------------------------
    st.subheader("Documents Linked to Claim")

    claim_lookup = st.text_input("Lookup Claim ID")

    if claim_lookup:
        docs = list_documents(claim_lookup, token)

        if docs is None or len(docs) == 0:
            st.info("No documents found for this claim.")
        else:
            for d in docs:
                with st.expander(f"{d['filename']} — {d['document_type']}"):
                    st.write(f"**Document ID:** {d['document_id']}")
                    st.write(f"**Uploaded:** {d['timestamp']}")
                    st.write(f"**Type:** {d['document_type']}")
                    st.write(f"**Claim ID:** {d.get('claim_id', 'N/A')}")
                    st.write(f"**Patient ID:** {d.get('patient_id', 'N/A')}")

                    if st.button(f"Delete {d['filename']}", key=f"del_{d['document_id']}"):
                        if delete_document(d["document_id"], token):
                            st.success("Document deleted.")
                        else:
                            st.error("Failed to delete document.")
