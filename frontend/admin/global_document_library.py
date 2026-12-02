import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_documents(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/documents", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def upload_document(name, category, file_bytes, token):
    headers = {"Authorization": f"Bearer {token}"}
    files = {
        "file": (name, file_bytes, "application/octet-stream")
    }
    data = {
        "name": name,
        "category": category
    }
    r = requests.post(
        f"{API_BASE}/admin/documents/upload",
        headers=headers,
        files=files,
        data=data
    )
    return r.status_code == 200


def global_document_library_page(token):
    st.title("Admin — Global Document Library")

    st.subheader("Upload Document")

    name = st.text_input("Document Name")
    category = st.selectbox(
        "Category",
        ["templates", "forms", "letters", "payer_packets", "compliance", "misc"]
    )
    file = st.file_uploader("Upload Document", type=None)

    if st.button("Upload Document"):
        if file is None:
            st.error("Please upload a file.")
        else:
            if upload_document(name, category, file.read(), token):
                st.success("Document uploaded successfully.")
            else:
                st.error("Failed to upload document.")

    st.subheader("Existing Documents")

    documents = get_documents(token)

    if documents is None or len(documents) == 0:
        st.info("No documents found.")
        return

    for doc in documents:
        with st.expander(f"{doc['name']} — {doc['category']}"):
            st.write(f"**Version:** {doc.get('version', 'N/A')}")
            st.write(f"**Uploaded At:** {doc['uploaded_at']}")
            st.write(f"**File Name:** {doc.get('file_name', 'N/A')}")

            download_url = doc.get("download_url")
            if download_url:
                st.markdown(f"[Download Document]({download_url})")
