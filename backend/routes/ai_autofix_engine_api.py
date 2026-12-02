from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/ai-autofix", tags=["AI Auto-Fix Engine"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

autofix_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# AUTO-FIX ENGINE
# ============================================================

def generate_narrative(metadata: Dict[str, Any]) -> str:
    cdt_codes = metadata.get("cdt_codes", [])
    patient = metadata.get("patient_name", "the patient")

    if any(code.startswith("D27") for code in cdt_codes):
        return f"Procedure D27 performed due to clinical necessity. Tooth structure compromised. Treatment justified for {patient}."

    return "Narrative not required for this claim."


def generate_perio_chart_request(metadata: Dict[str, Any]) -> str:
    if any(code.startswith("D43") for code in metadata.get("cdt_codes", [])):
        return "Perio chart required for D43 series. Please upload perio chart."
    return "No perio chart required."


def generate_xray_request(metadata: Dict[str, Any]) -> str:
    return "X-ray required for verification. Please upload diagnostic x-ray."


def generate_appeal_packet(metadata: Dict[str, Any], issues: list) -> str:
    return (
        "Appeal Packet:\n"
        f"- Patient: {metadata.get('patient_name', 'N/A')}\n"
        f"- Claim ID: {metadata.get('claim_id', 'N/A')}\n"
        "- Issues Identified:\n"
        + "\n".join([f"  • {i}" for i in issues]) +
        "\n- Recommended Appeal: Documentation corrected and justification provided."
    )


def generate_underpayment_packet(metadata: Dict[str, Any]) -> str:
    billed = metadata.get("billed_amount", 0)
    allowed = metadata.get("allowed_amount", 0)
    paid = metadata.get("paid_amount", 0)

    diff = allowed - paid

    return (
        "Underpayment Recovery Packet:\n"
        f"- Billed: ${billed}\n"
        f"- Allowed: ${allowed}\n"
        f"- Paid: ${paid}\n"
        f"- Underpaid: ${diff}\n"
        "- Recommended Action: Submit recovery request with supporting documentation."
    )


def auto_fix(metadata: Dict[str, Any], attachments: Dict[str, Any], audit: Dict[str, Any]) -> Dict[str, Any]:
    fixes = {}

    # Missing narrative
    if any("narrative" in issue.lower() for issue in audit["issues"]):
        fixes["generated_narrative"] = generate_narrative(metadata)

    # Missing perio chart
    if any("perio" in issue.lower() for issue in audit["issues"]):
        fixes["perio_chart_request"] = generate_perio_chart_request(metadata)

    # Missing x-rays
    if any("x-ray" in issue.lower() or "xray" in issue.lower() for issue in audit["issues"]):
        fixes["xray_request"] = generate_xray_request(metadata)

    # Appeal packet
    if audit["appeal_ready"]:
        fixes["appeal_packet"] = generate_appeal_packet(metadata, audit["issues"])

    # Underpayment packet
    if audit["underpayment_likely"]:
        fixes["underpayment_packet"] = generate_underpayment_packet(metadata)

    # Coding correction (simple heuristic)
    if any("downcoding" in issue.lower() for issue in audit["issues"]):
        fixes["coding_correction"] = "Coding corrected to match clinical documentation."

    return fixes


# ============================================================
# RUN AUTO-FIX
# ============================================================

@router.post("/{clinic_id}/{claim_id}")
def run_autofix(clinic_id: str, claim_id: str, payload: Dict[str, Any]):
    metadata = payload.get("metadata", {})
    attachments = payload.get("attachments", {})
    audit = payload.get("audit", {})

    fixes = auto_fix(metadata, attachments, audit)

    if clinic_id not in autofix_store:
        autofix_store[clinic_id] = {}

    autofix_store[clinic_id][claim_id] = fixes

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claim_id": claim_id,
        "fixes": fixes
    }


# ============================================================
# GET AUTO-FIX RESULTS
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def get_autofix(clinic_id: str, claim_id: str):
    clinic_data = autofix_store.get(clinic_id, {})
    fixes = clinic_data.get(claim_id)

    if not fixes:
        return {
            "status": "error",
            "message": "Auto-fix results not found"
        }

    return {
        "status": "success",
        "fixes": fixes
    }
