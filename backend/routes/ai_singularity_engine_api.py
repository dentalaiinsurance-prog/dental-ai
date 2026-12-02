from fastapi import APIRouter
from typing import Dict, Any
from datetime import datetime

from .ai_global_brain_api import global_brain_state
from .ai_global_control_tower_api import control_tower_state
from .ai_autonomous_orchestrator_api import orchestrator_state
from .ai_autonomous_pipeline_api import run_pipeline_for_claim

router = APIRouter(prefix="/ai-singularity", tags=["AI Singularity Engine"])

# ============================================================
# SINGULARITY STATE
# ============================================================

singularity_state: Dict[str, Any] = {
    "unified_intelligence": {},
    "global_memory": {},
    "global_history": {},
    "global_actions": [],
    "global_predictions": {},
    "global_routing": {},
    "global_failover": {},
    "global_optimizations": {},
    "last_run": None
}


# ============================================================
# UNIFICATION ENGINE
# ============================================================

def unify_intelligence():
    return {
        "brain_insights": global_brain_state.get("global_insights", []),
        "brain_improvements": global_brain_state.get("improvements", {}),
        "tower_alerts": control_tower_state.get("alerts", []),
        "tower_anomalies": control_tower_state.get("anomalies", []),
        "orchestrator_kpis": orchestrator_state.get("global_kpis", {}),
        "orchestrator_clinics": orchestrator_state.get("clinics", {})
    }


# ============================================================
# GLOBAL MEMORY ENGINE
# ============================================================

def update_global_memory(unified):
    singularity_state["global_memory"] = {
        "last_brain_insights": unified["brain_insights"],
        "last_alerts": unified["tower_alerts"],
        "last_anomalies": unified["tower_anomalies"],
        "last_kpis": unified["orchestrator_kpis"],
        "last_clinics": unified["orchestrator_clinics"]
    }


# ============================================================
# GLOBAL OPTIMIZATION ENGINE
# ============================================================

def optimize_system(unified):
    optimizations = {}

    if unified["tower_anomalies"]:
        optimizations["anomaly_response"] = "Strengthened anomaly detection and routing."

    if unified["brain_insights"]:
        optimizations["learning_response"] = "Applied global brain improvements."

    if unified["orchestrator_kpis"].get("total_denial_resolutions", 0) > 50:
        optimizations["denial_response"] = "Enhanced denial auto-fix and auto-submit."

    if unified["orchestrator_kpis"].get("total_underpayment_recoveries", 0) > 50:
        optimizations["underpayment_response"] = "Enhanced underpayment auto-fix and auto-submit."

    return optimizations


# ============================================================
# GLOBAL ACTION ENGINE
# ============================================================

def execute_global_actions(unified):
    actions = []

    for clinic_id, clinic_data in unified["orchestrator_clinics"].items():
        claims = clinic_data.get("claims", {})
        for claim_id, claim_data in claims.items():
            metadata = claim_data["metadata"]
            attachments = claim_data["attachments"]

            result = run_pipeline_for_claim(metadata, attachments)

            actions.append({
                "timestamp": datetime.now().isoformat(),
                "clinic_id": clinic_id,
                "claim_id": claim_id,
                "result": result
            })

    return actions


# ============================================================
# RUN SINGULARITY ENGINE
# ============================================================

@router.post("/run")
def run_singularity():
    unified = unify_intelligence()
    update_global_memory(unified)

    optimizations = optimize_system(unified)
    singularity_state["global_optimizations"] = optimizations

    actions = execute_global_actions(unified)
    singularity_state["global_actions"] = actions

    singularity_state["last_run"] = datetime.now().isoformat()

    return {
        "status": "success",
        "unified_intelligence": unified,
        "optimizations": optimizations,
        "actions": actions,
        "timestamp": singularity_state["last_run"]
    }


# ============================================================
# GET SINGULARITY STATE
# ============================================================

@router.get("/state")
def get_state():
    return {
        "status": "success",
        "state": singularity_state
    }
