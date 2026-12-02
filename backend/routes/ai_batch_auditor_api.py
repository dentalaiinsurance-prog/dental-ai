from fastapi import APIRouter
from typing import Dict, Any
from .ai_claim_auditor_api import run_ai_audit

router = APIRouter(prefix="/ai-batch-auditor", tags=["AI Batch Auditor"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

batch_audit_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# RUN BATCH AUDIT
# ============================================================

@router.post("/{clinic_id}")
def run_batch_audit(clinic_id: str, payload: Dict[str, Any]):
    """
    Run AI audit on all claims in a clinic.
    Payload must include:
    - claims: {
        claim_id: {
            metadata: {...},
            attachments: {...}
        }
      }
    """

    claims = payload.get("claims", {})

    results = {}

    for claim_id, claim_data in claims.items():
        metadata = claim_data.get("metadata", {})
        attachments = claim_data.get("attachments", {})

        audit_result = run_ai_audit(metadata, attachments)
        results[claim_id] = audit_result

    batch_audit_store[clinic_id] = results

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "results": results
    }


# ============================================================
# GET BATCH AUDIT RESULTS
# ============================================================

@router.get("/{clinic_id}")
def get_batch_results(clinic_id: str):
    audits = batch_audit_store.get(clinic_id)

    if not audits:
        return {
            "status": "error",
            "message": "No batch audit results found"
        }

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "results": audits
    }
