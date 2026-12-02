from fastapi import APIRouter
from typing import Dict, Any

from .ai_claim_auditor_api import run_ai_audit
from .ai_prediction_engine_api import predict_claim
from .ai_autofix_engine_api import auto_fix
from .ai_autosubmit_engine_api import auto_submit

router = APIRouter(prefix="/ai-autonomous", tags=["AI Autonomous Pipeline"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

pipeline_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# AUTONOMOUS PIPELINE
# ============================================================

def run_pipeline_for_claim(metadata: Dict[str, Any], attachments: Dict[str, Any]) -> Dict[str, Any]:
    """
    Full autonomous pipeline:
    1. Audit
    2. Prediction
    3. Auto-Fix
    4. Auto-Submit
    """

    # 1. Audit
    audit = run_ai_audit(metadata, attachments)

    # 2. Prediction
    prediction = predict_claim(metadata, attachments)

    # 3. Auto-Fix
    fixes = auto_fix(metadata, attachments, audit)

    # 4. Auto-Submit
    submissions = auto_submit(metadata, fixes, audit)

    return {
        "audit": audit,
        "prediction": prediction,
        "fixes": fixes,
        "submissions": submissions
    }


# ============================================================
# RUN PIPELINE FOR CLINIC
# ============================================================

@router.post("/{clinic_id}")
def run_pipeline(clinic_id: str, payload: Dict[str, Any]):
    """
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

        results[claim_id] = run_pipeline_for_claim(metadata, attachments)

    pipeline_store[clinic_id] = results

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "results": results
    }


# ============================================================
# GET PIPELINE RESULTS
# ============================================================

@router.get("/{clinic_id}")
def get_pipeline_results(clinic_id: str):
    data = pipeline_store.get(clinic_id)

    if not data:
        return {
            "status": "error",
            "message": "No pipeline results found"
        }

    return {
        "status": "success",
        "results": data
    }
