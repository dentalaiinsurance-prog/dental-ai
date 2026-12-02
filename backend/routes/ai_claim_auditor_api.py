from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/ai-auditor", tags=["AI Claim Auditor"])

# ============================================================
# SIMPLE IN-MEMORY STORE FOR AUDIT RESULTS
# ============================================================

audit_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# AI AUDIT LOGIC (RULE-BASED + HEURISTICS)
# ============================================================

def run_ai_audit(metadata: Dict[str, Any], attachments: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simulated AI audit engine.
    Uses heuristics to detect issues.
    """

    issues = []
    score = 100

    # Missing attachments
    if len(attachments) == 0:
        issues.append("No attachments uploaded.")
        score -= 20

    # Missing x-rays
    if not any("xray" in f.lower() for f in attachments.keys()):
        issues.append("Missing x-rays.")
        score -= 10

    # Missing perio chart
    if any(code.startswith("D43") for code in metadata.get("cdt_codes", [])):
        if not any("perio" in f.lower() for f in attachments.keys()):
            issues.append("Perio chart required but missing.")
            score -= 15

    # Missing narrative
    if any(code.startswith("D27") for code in metadata.get("cdt_codes", [])):
        if not any("narrative" in f.lower() for f in attachments.keys()):
            issues.append("Narrative required but missing.")
            score -= 10

    # Underpayment likelihood
    billed = metadata.get("billed_amount", 0)
    allowed = metadata.get("allowed_amount", 0)
    paid = metadata.get("paid_amount", 0)

    if allowed < billed:
        issues.append("Allowed amount lower than billed — possible downcoding.")
        score -= 10

    if paid < allowed:
        issues.append("Paid amount lower than allowed — likely underpayment.")
        score -= 15

    # Denial likelihood
    if metadata.get("claim_status", "").lower() == "denied":
        issues.append("Claim already denied — appeal recommended.")
        score -= 20

    # Documentation completeness
    if len(issues) == 0:
        issues.append("No issues detected — claim ready for submission.")

    return {
        "audit_score": max(score, 5),
        "issues": issues,
        "appeal_ready": score < 70,
        "underpayment_likely": paid < allowed,
        "denial_likely": score < 60
    }


# ============================================================
# RUN AUDIT
# ============================================================

@router.post("/{clinic_id}/{claim_id}")
def audit_claim(clinic_id: str, claim_id: str, payload: Dict[str, Any]):
    """
    Run AI audit on a claim.
    Payload must include:
    - metadata
    - attachments
    """

    metadata = payload.get("metadata", {})
    attachments = payload.get("attachments", {})

    result = run_ai_audit(metadata, attachments)

    if clinic_id not in audit_store:
        audit_store[clinic_id] = {}

    audit_store[clinic_id][claim_id] = result

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claim_id": claim_id,
        "audit": result
    }


# ============================================================
# GET AUDIT RESULT
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def get_audit(clinic_id: str, claim_id: str):
    clinic_data = audit_store.get(clinic_id, {})
    audit = clinic_data.get(claim_id)

    if not audit:
        return {
            "status": "error",
            "message": "Audit not found"
        }

    return {
        "status": "success",
        "audit": audit
    }
