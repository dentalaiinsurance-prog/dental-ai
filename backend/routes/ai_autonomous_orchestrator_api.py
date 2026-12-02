from fastapi import APIRouter
from typing import Dict, Any
from datetime import datetime

from .ai_autonomous_scheduler_api import run_scheduled_job
from .ai_autonomous_pipeline_api import run_pipeline_for_claim

router = APIRouter(prefix="/ai-orchestrator", tags=["AI Autonomous Orchestrator"])

# ============================================================
# GLOBAL STATE
# ============================================================

orchestrator_state: Dict[str, Any] = {
    "clinics": {},
    "global_logs": [],
    "global_kpis": {
        "total_claims_processed": 0,
        "total_issues_fixed": 0,
        "total_submissions": 0,
        "total_appeals": 0,
        "total_underpayment_recoveries": 0,
        "total_denial_resolutions": 0
    }
}


# ============================================================
# REGISTER CLINIC
# ============================================================

@router.post("/register-clinic/{clinic_id}")
def register_clinic(clinic_id: str, payload: Dict[str, Any]):
    """
    Register a clinic into the orchestrator.
    Payload must include:
    - claims: {...}
    - schedule: {...}
    """

    orchestrator_state["clinics"][clinic_id] = {
        "claims": payload.get("claims", {}),
        "schedule": payload.get("schedule", {}),
        "history": {}
    }

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "registered": orchestrator_state["clinics"][clinic_id]
    }


# ============================================================
# RUN FULL ORCHESTRATION FOR CLINIC
# ============================================================

@router.post("/run/{clinic_id}")
def run_orchestration(clinic_id: str):
    clinic = orchestrator_state["clinics"].get(clinic_id)

    if not clinic:
        return {
            "status": "error",
            "message": "Clinic not registered"
        }

    claims = clinic["claims"]
    schedule = clinic["schedule"]

    # Run scheduled job (pipeline)
    result = run_scheduled_job(clinic_id, claims)

    # Update history
    timestamp = result["timestamp"]
    clinic["history"][timestamp] = result["results"]

    # Update global KPIs
    for claim_id, data in result["results"].items():
        orchestrator_state["global_kpis"]["total_claims_processed"] += 1
        orchestrator_state["global_kpis"]["total_issues_fixed"] += len(data["fixes"])
        orchestrator_state["global_kpis"]["total_submissions"] += len(data["submissions"])

        if "appeal_submission" in data["submissions"]:
            orchestrator_state["global_kpis"]["total_appeals"] += 1

        if "underpayment_submission" in data["submissions"]:
            orchestrator_state["global_kpis"]["total_underpayment_recoveries"] += 1

        if "denial_resolution" in data["submissions"]:
            orchestrator_state["global_kpis"]["total_denial_resolutions"] += 1

    # Log global event
    orchestrator_state["global_logs"].append({
        "timestamp": timestamp,
        "clinic_id": clinic_id,
        "claims_processed": len(result["results"])
    })

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "run": result
    }


# ============================================================
# GET GLOBAL STATE
# ============================================================

@router.get("/state")
def get_state():
    return {
        "status": "success",
        "state": orchestrator_state
    }


# ============================================================
# GET CLINIC STATE
# ============================================================

@router.get("/clinic/{clinic_id}")
def get_clinic_state(clinic_id: str):
    clinic = orchestrator_state["clinics"].get(clinic_id)

    if not clinic:
        return {
            "status": "error",
            "message": "Clinic not registered"
        }

    return {
        "status": "success",
        "clinic": clinic
    }


# ============================================================
# GET GLOBAL LOGS
# ============================================================

@router.get("/logs")
def get_logs():
    return {
        "status": "success",
        "logs": orchestrator_state["global_logs"]
    }


# ============================================================
# GET GLOBAL KPIS
# ============================================================

@router.get("/kpis")
def get_kpis():
    return {
        "status": "success",
        "kpis": orchestrator_state["global_kpis"]
    }
