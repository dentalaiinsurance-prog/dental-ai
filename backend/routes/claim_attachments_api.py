from fastapi import APIRouter, UploadFile, File
from typing import Dict, Any

router = APIRouter(prefix="/claim-attachments", tags=["Claim Attachments"])

# ============================================================
# IN-MEMORY ATTACHMENT STORE
# ============================================================

attachment_store: Dict[str, Dict[str, Dict[str, Any]]] = {}


# ============================================================
# UPLOAD ATTACHMENT
# ============================================================

@router.post("/{clinic_id}/{claim_id}/upload")
async def upload_attachment(clinic_id: str, claim_id: str, file: UploadFile = File(...)):
    """
    Upload an attachment for a claim.
    Stores file content in memory (dev mode).
    """

    if clinic_id not in attachment_store:
        attachment_store[clinic_id] = {}

    if claim_id not in attachment_store[clinic_id]:
        attachment_store[clinic_id][claim_id] = {}

    content = await file.read()

    attachment_store[clinic_id][claim_id][file.filename] = {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
        "content": content
    }

    return {
        "status": "success",
        "message": "Attachment uploaded",
        "filename": file.filename,
        "size": len(content),
        "content_type": file.content_type
    }


# ============================================================
# LIST ATTACHMENTS
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def list_attachments(clinic_id: str, claim_id: str):
    """
    List all attachments for a claim.
    """

    clinic_data = attachment_store.get(clinic_id, {})
    claim_data = clinic_data.get(claim_id, {})

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claim_id": claim_id,
        "attachments": list(claim_data.keys())
    }


# ============================================================
# DOWNLOAD ATTACHMENT
# ============================================================

@router.get("/{clinic_id}/{claim_id}/download/{filename}")
def download_attachment(clinic_id: str, claim_id: str, filename: str):
    """
    Retrieve attachment metadata + raw content.
    """

    clinic_data = attachment_store.get(clinic_id, {})
    claim_data = clinic_data.get(claim_id, {})
    file_data = claim_data.get(filename)

    if not file_data:
        return {
            "status": "error",
            "message": "Attachment not found"
        }

    return {
        "status": "success",
        "filename": filename,
        "content_type": file_data["content_type"],
        "size": file_data["size"],
        "content": file_data["content"]
    }


# ============================================================
# DELETE ATTACHMENT
# ============================================================

@router.delete("/{clinic_id}/{claim_id}/delete/{filename}")
def delete_attachment(clinic_id: str, claim_id: str, filename: str):
    """
    Delete a specific attachment.
    """

    clinic_data = attachment_store.get(clinic_id, {})
    claim_data = clinic_data.get(claim_id, {})

    if filename not in claim_data:
        return {
            "status": "error",
            "message": "Attachment not found"
        }

    del claim_data[filename]

    return {
        "status": "success",
        "message": "Attachment deleted",
        "filename": filename
    }
