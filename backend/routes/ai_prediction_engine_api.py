from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/ai-predictor", tags=["AI Prediction Engine"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

prediction_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# PREDICTION ENGINE (HEURISTIC MODEL)
# ============================================================

def predict_claim(metadata: Dict[str, Any], attachments: Dict[str, Any]) -> Dict[str, Any]:
    """
    Heuristic-based prediction engine.
    Produces probabilities for:
    - denial
    - underpayment
    - documentation failure
    - appeal success
    - audit score forecast
    """

    billed = metadata.get("billed_amount", 0)
    allowed = metadata.get("allowed_amount", 0)
    paid = metadata.get("paid_amount", 0)
    cdt_codes = metadata.get("cdt_codes", [])
    status = metadata.get("claim_status", "").lower()

    # ============================================================
    # BASE PROBABILITIES
    # ============================================================

    denial_prob = 0.10
    underpay_prob = 0.10
    doc_fail_prob = 0.10
    appeal_success_prob = 0.50

    # ============================================================
    # DOCUMENTATION SIGNALS
    # ============================================================

    if len(attachments) == 0:
        doc_fail_prob += 0.40
        denial_prob += 0.20

    if any("xray" in f.lower() for f in attachments.keys()):
        doc_fail_prob -= 0.05

    if any(code.startswith("D43") for code in cdt_codes):
        if not any("perio" in f.lower() for f in attachments.keys()):
            doc_fail_prob += 0.25
            denial_prob += 0.15

    if any(code.startswith("D27") for code in cdt_codes):
        if not any("narrative" in f.lower() for f in attachments.keys()):
            doc_fail_prob += 0.20
            denial_prob += 0.10

    # ============================================================
    # FINANCIAL SIGNALS
    # ============================================================

    if allowed < billed:
        denial_prob += 0.15

    if paid < allowed:
        underpay_prob += 0.30

    # ============================================================
    # STATUS SIGNALS
    # ============================================================

    if status == "denied":
        denial_prob = 0.95
        appeal_success_prob = 0.70

    # ============================================================
    # AUDIT SCORE FORECAST
    # ============================================================

    audit_score_forecast = 100
    audit_score_forecast -= doc_fail_prob * 50
    audit_score_forecast -= denial_prob * 40
    audit_score_forecast -= underpay_prob * 30

    audit_score_forecast = max(5, min(audit_score_forecast, 100))

    # ============================================================
    # CLAMP PROBABILITIES
    # ============================================================

    denial_prob = min(max(denial_prob, 0), 1)
    underpay_prob = min(max(underpay_prob, 0), 1)
    doc_fail_prob = min(max(doc_fail_prob, 0), 1)
    appeal_success_prob = min(max(appeal_success_prob, 0), 1)

    return {
        "denial_probability": round(denial_prob, 2),
        "underpayment_probability": round(underpay_prob, 2),
        "documentation_failure_probability": round(doc_fail_prob, 2),
        "appeal_success_probability": round(appeal_success_prob, 2),
        "audit_score_forecast": audit_score_forecast
    }


# ============================================================
# RUN PREDICTION
# ============================================================

@router.post("/{clinic_id}/{claim_id}")
def predict(clinic_id: str, claim_id: str, payload: Dict[str, Any]):
    metadata = payload.get("metadata", {})
    attachments = payload.get("attachments", {})

    result = predict_claim(metadata, attachments)

    if clinic_id not in prediction_store:
        prediction_store[clinic_id] = {}

    prediction_store[clinic_id][claim_id] = result

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claim_id": claim_id,
        "prediction": result
    }


# ============================================================
# GET PREDICTION
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def get_prediction(clinic_id: str, claim_id: str):
    clinic_data = prediction_store.get(clinic_id, {})
    pred = clinic_data.get(claim_id)

    if not pred:
        return {
            "status": "error",
            "message": "Prediction not found"
        }

    return {
        "status": "success",
        "prediction": pred
    }
