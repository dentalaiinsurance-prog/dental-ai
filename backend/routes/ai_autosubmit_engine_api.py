from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/ai-autosubmit", tags=["AI Auto-Submit Engine"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

autosubmit_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# AUTO-SUBMIT ENGINE
# ============================================================

def submit_corrected_claim(metadata: Dict[str, Any], fixes: Dict[str, Any]) -> str:
    return (
        "Corrected Claim Submission:\n"
        f"- Claim ID: {metadata.get('claim_id', 'N/A')}\n"
        f"- Patient: {metadata.get('patient_name', 'N/A')}\n"
        "- Submitted corrected documentation and coding.\n"
        "- Included auto-generated narrative and attachments.\n"
    )


def submit_appeal(fixes: Dict[str, Any]) -> str:
    return (
        "Appeal Submission:\n"
        "- Appeal packet submitted to payer.\n"
        "- Included justification, corrected documentation, and supporting evidence.\n"
        f"- Packet:\n{fixes.get('appeal_packet', 'N/A')}"
    )


def submit_underpayment_recovery(fixes: Dict[str, Any]) -> str:
    return (
        "Underpayment Recovery Submission:\n"
        "- Submitted recovery request to payer.\n"
        f"- Packet:\n{fixes.get('underpayment_packet', 'N/A')}"
    )


def submit_denial_resolution(fixes: Dict[str, Any]) -> str:
    return (
        "Denial Resolution Submission:\n"
        "- Submitted denial resolution packet.\n"
        "- Included corrected documentation and appeal justification.\n"
    )


def submit_documentation_request(fixes: Dict[str, Any]) -> str:
    return (
        "Documentation Request Submission:\n"
        "- Sent request to clinic for missing documentation.\n"
        f"- Requests:\n"
        f"  • Perio: {fixes.get('perio_chart_request', 'None')}\n"
        f"  • X-ray: {fixes.get('xray_request', 'None')}\n"
    )


def auto_submit(metadata: Dict[str, Any], fixes: Dict[str, Any], audit: Dict[str, Any]) -> Dict[str, Any]:
    submissions = {}

    # Corrected claim submission
    submissions["corrected_claim"] = submit_corrected_claim(metadata, fixes)

    # Appeal submission
    if audit.get("appeal_ready"):
        submissions["appeal_submission"] = submit_appeal(fixes)

    # Underpayment recovery submission
    if audit.get("underpayment_likely"):
        submissions["underpayment_submission"] = submit_underpayment_recovery(fixes)

    # Denial resolution submission
    if audit.get("denial_likely"):
        submissions["denial_resolution"] = submit_denial_resolution(fixes)

    # Documentation request submission
    if any(key in fixes for key in ["perio_chart_request", "xray_request"]):
        submissions["documentation_request"] = submit_documentation_request(fixes)

    return submissions


# ============================================================
# RUN AUTO-SUBMIT
# ============================================================

@router.post("/{clinic_id}/{claim_id}")
def run_autosubmit(clinic_id: str, claim_id: str, payload: Dict[str, Any]):
    metadata = payload.get("metadata", {})
    fixes = payload.get("fixes", {})
    audit = payload.get("audit", {})

    submissions = auto_submit(metadata, fixes, audit)

    if clinic_id not in autosubmit_store:
        autosubmit_store[clinic_id] = {}

    autosubmit_store[clinic_id][claim_id] = submissions

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "claim_id": claim_id,
        "submissions": submissions
    }


# ============================================================
# GET AUTO-SUBMIT RESULTS
# ============================================================

@router.get("/{clinic_id}/{claim_id}")
def get_autosubmit(clinic_id: str, claim_id: str):
    clinic_data = autosubmit_store.get(clinic_id, {})
    submissions = clinic_data.get(claim_id)

    if not submissions:
        return {
            "status": "error",
            "message": "Auto-submit results not found"
        }

    return {
        "status": "success",
        "submissions": submissions
    }
