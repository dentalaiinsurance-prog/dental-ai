import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def search_documents(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/documents/search", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def update_tags(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/documents/update_tags", headers=headers, json=payload)
    return r.status_code == 200


def attachment_tagging_search_page(token):
    st.title("🔎 Attachment Tagging & Search")

    # -------------------------
    # Search Filters
    # -------------------------
    st.subheader("Search Filters")

    claim_id = st.text_input("Claim ID (optional)")
    patient_id = st.text_input("Patient ID (optional)")
    doc_type = st.selectbox(
        "Document Type (optional)",
        ["", "EOB", "ERA", "X-Ray", "Chart Note", "Appeal Letter", "Corrected Claim", "Misc"]
    )
    keyword = st.text_input("Keyword Search (OCR text, filename, metadata)")
    uploader = st.text_input("Uploaded By (optional)")

    date_from = st.date_input("Date From (optional)")
    date_to = st.date_input("Date To (optional)")

    if st.button("Search"):
        payload = {
            "claim_id": claim_id or None,
            "patient_id": patient_id or None,
            "document_type": doc_type or None,
            "keyword": keyword or None,
            "uploader": uploader or None,
            "date_from": str(date_from) if date_from else None,
            "date_to": str(date_to) if date_to else None
        }
        results = search_documents(payload, token)
    else:
        results = None

    st.write("---")

    # -------------------------
    # Search Results
    # -------------------------
    st.subheader("Search Results")

    if results is None:
        st.info("No search results yet.")
        return

    if len(results) == 0:
        st.warning("No documents matched your search.")
        return

    for doc in results:
        with st.expander(f"{doc['filename']} — {doc['document_type']}"):
            st.write(f"**Document ID:** {doc['document_id']}")
            st.write(f"**Uploaded:** {doc['timestamp']}")
            st.write(f"**Uploaded By:** {doc.get('uploader', 'N/A')}")
            st.write(f"**Claim ID:** {doc.get('claim_id', 'N/A')}")
            st.write(f"**Patient ID:** {doc.get('patient_id', 'N/A')}")

            # Current tags
            st.write("### Current Tags")
            current_tags = ", ".join(doc.get("tags", [])) or "No tags"
            st.write(current_tags)

            # Update tags
            st.write("### Update Tags")
            new_tags = st.text_input(
                f"Tags for {doc['document_id']} (comma separated)",
                value=current_tags,
                key=f"tags_{doc['document_id']}"
            )

            if st.button(f"Save Tags {doc['document_id']}", key=f"save_{doc['document_id']}"):
                payload = {
                    "document_id": doc["document_id"],
                    "tags": [t.strip() for t in new_tags.split(",") if t.strip()]
                }
                if update_tags(payload, token):
                    st.success("Tags updated.")
                else:
                    st.error("Failed to update tags.")
