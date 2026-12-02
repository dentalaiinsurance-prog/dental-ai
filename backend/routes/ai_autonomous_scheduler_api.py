from fastapi import APIRouter
from typing import Dict, Any
from datetime import datetime

from .ai_autonomous_pipeline_api import run_pipeline_for_claim

router = APIRouter(prefix="/ai-scheduler", tags=["AI Autonomous Scheduler"])

# ============================================================
# IN-MEMORY STORE
# ============================================================

schedule_store: Dict[str, Dict[str, Any]] = {}
history_store: Dict[str, Dict[str, Any]] = {}


# ============================================================
# RUN SCHEDULED JOB
# ============================================================

def run_scheduled_job(clinic_id: str, claims: Dict[str, Any]) -> Dict[str, Any]:
    results = {}

    for claim_id, claim_data in claims.items():
        metadata = claim_data.get("metadata", {})
        attachments = claim_data.get("attachments", {})

        results[claim_id] = run_pipeline_for_claim(metadata, attachments)

    timestamp = datetime.now().isoformat()

    if clinic_id not in history_store:
        history_store[clinic_id] = {}

    history_store[clinic_id][timestamp] = results

    return {
        "timestamp": timestamp,
        "results": results
    }


# ============================================================
# CREATE SCHEDULE
# ============================================================

@router.post("/create/{clinic_id}")
def create_schedule(clinic_id: str, payload: Dict[str, Any]):
    """
    Payload must include:
    - frequency: "hourly" | "nightly" | "realtime"
    - claims: {...}
    """

    frequency = payload.get("frequency")
    claims = payload.get("claims", {})

    schedule_store[clinic_id] = {
        "frequency": frequency,
        "claims": claims
    }

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "schedule": schedule_store[clinic_id]
    }


# ============================================================
# RUN SCHEDULE MANUALLY
# ============================================================

@router.post("/run/{clinic_id}")
def run_schedule_now(clinic_id: str):
    schedule = schedule_store.get(clinic_id)

    if not schedule:
        return {
            "status": "error",
            "message": "No schedule found"
        }

    claims = schedule["claims"]
    result = run_scheduled_job(clinic_id, claims)

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "run": result
    }


# ============================================================
# GET SCHEDULE
# ============================================================

@router.get("/schedule/{clinic_id}")
def get_schedule(clinic_id: str):
    schedule = schedule_store.get(clinic_id)

    if not schedule:
        return {
            "status": "error",
            "message": "No schedule found"
        }

    return {
        "status": "success",
        "schedule": schedule
    }


# ============================================================
# GET HISTORY
# ============================================================

@router.get("/history/{clinic_id}")
def get_history(clinic_id: str):
    history = history_store.get(clinic_id)

    if not history:
        return {
            "status": "error",
            "message": "No history found"
        }

    return {
        "status": "success",
        "history": history
    }
