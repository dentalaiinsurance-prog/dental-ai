import streamlit as st
import requests
import base64

API_BASE = "http://localhost:8000"


def list_documents_for_claim(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/list/{claim_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def list_documents_for_patient(patient_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/list/patient/{patient_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def get_document(document_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/documents/get/{document_id}", headers=headers)
    return r.json() if r.status_code == 200 else None


def attachment_viewer_page(token):
    st.title("🖼️ Attachment Viewer")

    mode = st.radio("View attachments by:", ["Claim ID", "Patient ID"])

    if mode == "Claim ID":
        lookup = st.text_input("Enter Claim ID")
        if not lookup:
            return
        docs = list_documents_for_claim(lookup, token)
    else:
        lookup = st.text_input("Enter Patient ID")
        if not lookup:
            return
        docs = list_documents_for_patient(lookup, token)

    if docs is None or len(docs) == 0:
        st.info("No attachments found.")
        return

    st.subheader("Attachments")

    for d in docs:
        with st.expander(f"{d['filename']} — {d['document_type']}"):
            st.write(f"**Document ID:** {d['document_id']}")
            st.write(f"**Uploaded:** {d['timestamp']}")
            st.write(f"**Type:** {d['document_type']}")
            st.write(f"**Claim ID:** {d.get('claim_id', 'N/A')}")
            st.write(f"**Patient ID:** {d.get('patient_id', 'N/A')}")

            if st.button(f"View {d['filename']}", key=f"view_{d['document_id']}"):
                doc = get_document(d["document_id"], token)
                if doc is None:
                    st.error("Unable to load document.")
                else:
                    st.write("### Preview")

                    if doc["content_type"] == "application/pdf":
                        st.download_button(
                            "Download PDF",
                            base64.b64decode(doc["base64"]),
                            file_name=d["filename"],
                            mime="application/pdf"
                        )
                        st.write("PDF preview not supported natively — download to view.")
                    else:
                        # Image preview
                        st.image(base64.b64decode(doc["base64"]), use_column_width=True)

                    # OCR preview if available
                    if doc.get("ocr_text"):
                        st.write("---")
                        st.write("### OCR Text")
                        st.text_area("Extracted Text", doc["ocr_text"], height=200)
