import os
from celery import Celery
from sqlalchemy.orm import Session

from db.database import SessionLocal
from db.models import Claim, Patient

# Import your automation service functions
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


# ============================================================
# CELERY CONFIG
# ============================================================

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "automation_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

celery_app.conf.task_routes = {
    "tasks.run_claim_pipeline": {"queue": "claims"},
    "tasks.run_patient_pipeline": {"queue": "patients"},
    "tasks.run_daily_cycle": {"queue": "daily"},
}


# ============================================================
# CLAIM PIPELINE TASK
# ============================================================

@celery_app.task(name="tasks.run_claim_pipeline")
def run_claim_pipeline(claim_id: int):
    """
    Full claim automation pipeline executed asynchronously.
    """

    db: Session = SessionLocal()
    claim = db.query(Claim).filter(Claim.id == claim_id).first()

    if not claim:
        db.close()
        return {"error": f"Claim {claim_id} not found"}

    results = []

    # Run each step
    results.append(run_eligibility_for_claim(str(claim_id)))
    results.append(run_claim_audit(str(claim_id)))
    results.append(run_denial_prediction_for_claim(str(claim_id)))
    results.append(refresh_claim_status(str(claim_id)))
    results.append(process_eobs_for_claim(str(claim_id)))
    results.append(process_eras_for_claim(str(claim_id)))
    results.append(detect_underpayments_for_claim(str(claim_id)))
    results.append(generate_appeal_for_claim(str(claim_id)))

    db.close()

    return {
        "claim_id": claim_id,
        "pipeline": "claim_full_automation",
        "steps": results,
    }


# ============================================================
# PATIENT PIPELINE TASK
# ============================================================

@celery_app.task(name="tasks.run_patient_pipeline")
def run_patient_pipeline(patient_id: int):
    """
    Full patient automation pipeline executed asynchronously.
    """

    db: Session = SessionLocal()
    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        db.close()
        return {"error": f"Patient {patient_id} not found"}

    results = []

    results.append(generate_notes_for_patient(str(patient_id)))
    results.append(optimize_treatment_plan_for_patient(str(patient_id)))
    results.append(send_automation_notifications_for_patient(str(patient_id)))

    db.close()

    return {
        "patient_id": patient_id,
        "pipeline": "patient_full_automation",
        "steps": results,
    }


# ============================================================
# DAILY AUTOMATION CYCLE
# ============================================================

@celery_app.task(name="tasks.run_daily_cycle")
def run_daily_cycle():
    """
    Runs daily automation tasks for all claims and patients.
    """

    db: Session = SessionLocal()

    claims = db.query(Claim).all()
    patients = db.query(Patient).all()

    claim_results = []
    patient_results = []

    # Run claim pipelines
    for claim in claims:
        claim_results.append(run_claim_pipeline.delay(claim.id))

    # Run patient pipelines
    for patient in patients:
        patient_results.append(run_patient_pipeline.delay(patient.id))

    db.close()

    return {
        "pipeline": "daily_cycle",
        "claims_scheduled": len(claim_results),
        "patients_scheduled": len(patient_results),
    }
