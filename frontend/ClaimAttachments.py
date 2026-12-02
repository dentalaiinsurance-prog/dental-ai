import streamlit as st
import requests

UPLOAD_API = "http://localhost:8000/claim-attachments"
LIST_API = "http://localhost:8000/claim-attachments"
DOWNLOAD_API = "http://localhost:8000/claim-attachments"
DELETE_API = "http://localhost:8000/claim-attachments"


# ============================================================
# API CALLS
# ============================================================

def upload_attachment(clinic_id: str, claim_id: str, file):
    try:
        response = requests.post(
            f"{UPLOAD_API}/{clinic_id}/{claim_id}/upload",
            files={"file": (file.name, file.getvalue(), file.type)}
        )
        return response.json()
    except Exception:
        return {"status": "error", "message": "Upload failed"}


def list_attachments(clinic_id: str, claim_id: str):
    try:
        response = requests.get(f"{LIST_API}/{clinic_id}/{claim_id}")
        return response.json()
    except Exception:
        return {"status": "error", "attachments": []}


def download_attachment(clinic_id: str, claim_id: str, filename: str):
    try:
        response = requests.get(f"{DOWNLOAD_API}/{clinic_id}/{claim_id}/download/{filename}")
        return response.json()
    except Exception:
        return {"status": "error", "message": "Download failed"}


def delete_attachment(clinic_id: str, claim_id: str, filename: str):
    try:
        response = requests.delete(f"{DELETE_API}/{clinic_id}/{claim_id}/delete/{filename}")
        return response.json()
    except Exception:
        return {"status": "error", "message": "Delete failed"}


# ============================================================
# PAGE UI
# ============================================================

st.title("📎 Claim Attachments")
st.caption("Upload, view, download, and delete claim documentation.")

clinic_id = st.text_input("Clinic ID", "clinic_001")
claim_id = st.text_input("Claim ID", "CLAIM-12345")

st.markdown("---")

if not claim_id:
    st.info("Enter a claim ID to manage attachments.")
    st.stop()

# ============================================================
# UPLOAD ATTACHMENT
# ============================================================

st.subheader("⬆️ Upload Attachment")

uploaded_file = st.file_uploader("Choose a file", type=None)

if uploaded_file and st.button("Upload"):
    result = upload_attachment(clinic_id, claim_id, uploaded_file)

    if result.get("status") == "success":
        st.success(f"Uploaded: {result['filename']} ({result['size']} bytes)")
    else:
        st.error(result.get("message", "Upload failed"))

st.markdown("---")

# ============================================================
# LIST ATTACHMENTS
# ============================================================

st.subheader("📋 Attached Files")

attachments_data = list_attachments(clinic_id, claim_id)
attachments = attachments_data.get("attachments", [])

if not attachments:
    st.info("No attachments found for this claim.")
else:
    for filename in attachments:
        st.write(f"- {filename}")

st.markdown("---")

# ============================================================
# DOWNLOAD ATTACHMENT
# ============================================================

st.subheader("⬇️ Download Attachment")

download_filename = st.text_input("Filename to Download")

if st.button("Download"):
    result = download_attachment(clinic_id, claim_id, download_filename)

    if result.get("status") == "success":
        st.success(f"Downloaded: {result['filename']} ({result['size']} bytes)")
        st.write("Content (raw bytes):")
        st.code(result["content"])
    else:
        st.error(result.get("message", "Download failed"))

st.markdown("---")

# ============================================================
# DELETE ATTACHMENT
# ============================================================

st.subheader("🗑️ Delete Attachment")

delete_filename = st.text_input("Filename to Delete")

if st.button("Delete"):
    result = delete_attachment(clinic_id, claim_id, delete_filename)

    if result.get("status") == "success":
        st.success(f"Deleted: {result['filename']}")
    else:
        st.error(result.get("message", "Delete failed"))

st.markdown("---")

# ============================================================
# END OF FILE
# ============================================================
