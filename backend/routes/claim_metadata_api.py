from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/claim-metadata", tags=["Claim Metadata"])


# ============================================================
# IN-MEMORY CLAIM METADATA STORE
# ============================================================

claim_metadata_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# ADD OR UPDATE CLAIM METADATA
# ============================================================

@router.post("/{clinic_id}/{claim_id}")
def save_claim_metadata(clinic_id: str, claim_id: str, payload: Dict[str, Any]):
    """
    Save or update metadata for a claim.
    """

    if clinic_id not in claim_metadata_store:
        claim_metadata_store[clinic_id] = {}

    claim_metadata_store[clinic_id][claim_id] = payload

    return {
        "status": "success",
        "message": "Claim metadata saved",
        "claim_id": claim_id,
        "metadata": payload
    }


# ============================================================
# GET CLAIM METADATA
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def get_claim_metadata(clinic_id: str, claim_id: str):
    """
    Retrieve metadata for a claim.
    """

    clinic_data = claim_metadata_store.get(clinic_id, {})
    metadata = clinic_data.get(claim_id)

    if not metadata:
        return {
            "status": "error",
            "message": "Claim metadata not found",
            "claim_id": claim_id
        }

    return {
        "status": "success",
        "claim_id": claim_id,
        "metadata": metadata
    }


# ============================================================
# DELETE CLAIM METADATA
# ============================================================

@router.delete("/{clinic_id}/{claim_id}")
def delete_claim_metadata(clinic_id: str, claim_id: str):
    """
    Delete metadata for a claim.
    """

    clinic_data = claim_metadata_store.get(clinic_id, {})

    if claim_id not in clinic_data:
        return {
            "status": "error",
            "message": "Claim metadata not found"
        }

    del clinic_data[claim_id]

    return {
        "status": "success",
        "message": "Claim metadata deleted",
        "claim_id": claim_id
    }


# ============================================================
# LIST ALL CLAIMS FOR A CLINIC
# ============================================================

@router.get("/{clinic_id}")
def list_claims(clinic_id: str):
    """
    List all claims for a clinic.
    """

    clinic_data = claim_metadata_store.get(clinic_id, {})

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claims": list(clinic_data.keys()),
        "metadata": clinic_data
    }
