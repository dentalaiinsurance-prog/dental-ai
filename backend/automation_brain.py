from typing import Dict, Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db.database import get_db
from db.models import Claim, Patient, AutomationLog

# Import real service logic (these call your actual backend endpoints)
from services.eligibility import run_eligibility_for_claim
from services.claim_audit import run_claim_audit
from services.denial_prediction import run_denial_prediction_for_claim
from services.status_tracker import refresh_claim_status
from services.eob import process_eobs_for_claim
from services.era import process_eras_for_claim
from services.underpayment import detect_underpayments_for_claim
from services.appeals import generate_appeal_for_claim
from services.notes import generate_notes_for_patient
from services.treatment import optimize_treatment_plan_for_patient
from services.communication import send_automation_notifications_for_patient

router = APIRouter(prefix="/automation/brain", tags=["automation_brain"])


# ============================================================
# INTERNAL LOGGING FUNCTION
# ============================================================

def _log_step(db: Session, claim_id: int | None, step: str, response: Dict[str, Any]) -> None:
    log = AutomationLog(
        claim_id=claim_id,
        step=step,
        response=response,
    )
    db.add(log)
    db.commit()
    db.refresh(log)


# ============================================================
# STATUS ENDPOINT
# ============================================================

@router.get("/status")
def get_automation_brain_status() -> Dict[str, Any]:
    return {
        "status": "online",
        "pipelines": {
            "claim": [
                "eligibility",
                "claim_audit",
                "denial_prediction",
                "status_refresh",
                "eob_processing",
                "era_processing",
                "underpayment_detection",
                "appeal_generation",
            ],
            "patient": [
                "clinical_notes",
                "treatment_plan",
                "communications",
            ],
            "daily": [
                "batch_claim_pipeline",
                "batch_patient_pipeline",
            ],
        },
    }


# ============================================================
# CLAIM AUTOMATION PIPELINE
# ============================================================

@router.post("/run-claim")
def run_full_automation_for_claim(
    payload: Dict[str, Any],
    db: Session = Depends(get_db),
) -> Dict[str, Any]:

    claim_id = payload.get("claim_id")
    if not claim_id:
        return {"error": "claim_id is required"}

    claim = db.query(Claim).filter(Claim.id == claim_id).first()
    if not claim:
        return {"error": f"Claim {claim_id} not found"}

    steps: List[Dict[str, Any]] = []

    # 1. Eligibility
    s1 = run_eligibility_for_claim(str(claim_id))
    steps.append(s1)
    _log_step(db, claim_id=claim.id, step="eligibility", response=s1)

    # 2. Claim Audit
    s2 = run_claim_audit(str(claim_id))
    steps.append(s2)
    _log_step(db, claim_id=claim.id, step="claim_audit", response=s2)

    # 3. Denial Prediction
    s3 = run_denial_prediction_for_claim(str(claim_id))
    steps.append(s3)
    _log_step(db, claim_id=claim.id, step="denial_prediction", response=s3)

    # 4. Status Refresh
    s4 = refresh_claim_status(str(claim_id))
    steps.append(s4)
    _log_step(db, claim_id=claim.id, step="status_refresh", response=s4)

    # 5. EOB Processing
    s5 = process_eobs_for_claim(str(claim_id))
    steps.append(s5)
    _log_step(db, claim_id=claim.id, step="eob_processing", response=s5)

    # 6. ERA Processing
    s6 = process_eras_for_claim(str(claim_id))
    steps.append(s6)
    _log_step(db, claim_id=claim.id, step="era_processing", response=s6)

    # 7. Underpayment Detection
    s7 = detect_underpayments_for_claim(str(claim_id))
    steps.append(s7)
    _log_step(db, claim_id=claim.id, step="underpayment_detection", response=s7)

    # 8. Appeal Generation
    s8 = generate_appeal_for_claim(str(claim_id))
    steps.append(s8)
    _log_step(db, claim_id=claim.id, step="appeal_generation", response=s8)

    return {
        "claim_id": claim_id,
        "pipeline": "claim_full_automation",
        "steps": steps,
    }


# ============================================================
# PATIENT AUTOMATION PIPELINE
# ============================================================

@router.post("/run-patient")
def run_full_automation_for_patient(
    payload: Dict[str, Any],
    db: Session = Depends(get_db),
) -> Dict[str, Any]:

    patient_id = payload.get("patient_id")
    if not patient_id:
        return {"error": "patient_id is required"}

    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        return {"error": f"Patient {patient_id} not found"}

    steps: List[Dict[str, Any]] = []

    # 1. Clinical Notes
    s1 = generate_notes_for_patient(str(patient_id))
    steps.append(s1)
    _log_step(db, claim_id=None, step="clinical_notes", response=s1)

    # 2. Treatment Plan Optimization
    s2 = optimize_treatment_plan_for_patient(str(patient_id))
    steps.append(s2)
    _log_step(db, claim_id=None, step="treatment_plan", response=s2)

    # 3. Communications
    s3 = send_automation_notifications_for_patient(str(patient_id))
    steps.append(s3)
    _log_step(db, claim_id=None, step="communications", response=s3)

    return {
        "patient_id": patient_id,
        "pipeline": "patient_full_automation",
        "steps": steps,
    }


# ============================================================
# DAILY AUTOMATION PIPELINE
# ============================================================

@router.post("/run-daily")
def run_daily_automation_cycle(
    db: Session = Depends(get_db),
) -> Dict[str, Any]:

    _log_step(
        db,
        claim_id=None,
        step="daily_cycle",
        response={"status": "scheduled"}
    )

    return {
        "pipeline": "daily_cycle",
        "status": "scheduled",
        "details": "Daily automation cycle would enqueue claim and patient pipelines.",
    }
