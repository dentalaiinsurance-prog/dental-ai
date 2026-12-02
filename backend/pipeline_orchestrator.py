from typing import Dict, Any, Callable, List
from logging_config import get_logger
from config import settings

# Import service functions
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


logger = get_logger("pipeline")


# ============================================================
# CLAIM PIPELINE STEP MAP
# ============================================================

CLAIM_STEP_MAP: Dict[str, Callable[[str], Dict[str, Any]]] = {
    "eligibility": run_eligibility_for_claim,
    "audit": run_claim_audit,
    "denial_prediction": run_denial_prediction_for_claim,
    "status": refresh_claim_status,
    "eob": process_eobs_for_claim,
    "era": process_eras_for_claim,
    "underpayment": detect_underpayments_for_claim,
    "appeal": generate_appeal_for_claim,
}


# ============================================================
# PATIENT PIPELINE STEP MAP
# ============================================================

PATIENT_STEP_MAP: Dict[str, Callable[[str], Dict[str, Any]]] = {
    "notes": generate_notes_for_patient,
    "treatment": optimize_treatment_plan_for_patient,
    "communication": send_automation_notifications_for_patient,
}


# ============================================================
# EXECUTE CLAIM PIPELINE
# ============================================================

def execute_claim_pipeline(claim_id: str) -> Dict[str, Any]:
    logger.info({
        "event": "pipeline_start",
        "type": "claim",
        "claim_id": claim_id,
        "steps": settings.CLAIM_PIPELINE_STEPS,
    })

    results = []

    for step in settings.CLAIM_PIPELINE_STEPS:
        func = CLAIM_STEP_MAP.get(step)

        if not func:
            logger.error({
                "event": "pipeline_error",
                "type": "claim",
                "step": step,
                "message": "Unknown pipeline step",
            })
            continue

        # Feature flag check
        if step == "underpayment" and not settings.ENABLE_UNDERPAYMENT_PIPELINE:
            continue
        if step == "appeal" and not settings.ENABLE_APPEALS_PIPELINE:
            continue

        try:
            result = func(claim_id)
            results.append(result)

            logger.info({
                "event": "pipeline_step",
                "type": "claim",
                "step": step,
                "claim_id": claim_id,
                "status": "completed",
            })

        except Exception as exc:
            logger.error({
                "event": "pipeline_failure",
                "type": "claim",
                "step": step,
                "claim_id": claim_id,
                "error": str(exc),
            })
            results.append({
                "step": step,
                "status": "failed",
                "error": str(exc),
            })

    return {
        "claim_id": claim_id,
        "pipeline": "claim_dynamic",
        "steps": results,
    }


# ============================================================
# EXECUTE PATIENT PIPELINE
# ============================================================

def execute_patient_pipeline(patient_id: str) -> Dict[str, Any]:
    logger.info({
        "event": "pipeline_start",
        "type": "patient",
        "patient_id": patient_id,
        "steps": settings.PATIENT_PIPELINE_STEPS,
    })

    results = []

    if not settings.ENABLE_PATIENT_PIPELINE:
        return {
            "patient_id": patient_id,
            "pipeline": "patient_dynamic",
            "steps": [],
            "status": "disabled",
        }

    for step in settings.PATIENT_PIPELINE_STEPS:
        func = PATIENT_STEP_MAP.get(step)

        if not func:
            logger.error({
                "event": "pipeline_error",
                "type": "patient",
                "step": step,
                "message": "Unknown pipeline step",
            })
            continue

        try:
            result = func(patient_id)
            results.append(result)

            logger.info({
                "event": "pipeline_step",
                "type": "patient",
                "step": step,
                "patient_id": patient_id,
                "status": "completed",
            })

        except Exception as exc:
            logger.error({
                "event": "pipeline_failure",
                "type": "patient",
                "step": step,
                "patient_id": patient_id,
                "error": str(exc),
            })
            results.append({
                "step": step,
                "status": "failed",
                "error": str(exc),
            })

    return {
        "patient_id": patient_id,
        "pipeline": "patient_dynamic",
        "steps": results,
    }
