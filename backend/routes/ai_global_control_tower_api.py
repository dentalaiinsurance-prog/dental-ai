from fastapi import APIRouter
from typing import Dict, Any
from datetime import datetime

from .ai_autonomous_orchestrator_api import orchestrator_state
from .ai_autonomous_pipeline_api import run_pipeline_for_claim

router = APIRouter(prefix="/ai-controltower", tags=["AI Global Control Tower"])

# ============================================================
# GLOBAL CONTROL TOWER STATE
# ============================================================

control_tower_state: Dict[str, Any] = {
    "routing_rules": {},
    "load_balancer": {},
    "failover_map": {},
    "alerts": [],
    "anomalies": [],
    "global_safety": {
        "throttle_enabled": False,
        "max_claims_per_minute": 500,
        "max_failures_before_pause": 50,
        "system_paused": False
    }
}


# ============================================================
# ROUTING ENGINE
# ============================================================

def route_claim(clinic_id: str, claim_id: str) -> str:
    """
    Determines which orchestrator or region handles the claim.
    Simple heuristic: route by clinic prefix.
    """

    if clinic_id.startswith("west"):
        return "region_west"
    if clinic_id.startswith("east"):
        return "region_east"
    if clinic_id.startswith("intl"):
        return "region_global"

    return "region_default"


# ============================================================
# LOAD BALANCER
# ============================================================

def balance_load(region: str) -> str:
    """
    Selects the best orchestrator for the region.
    """

    region_map = {
        "region_west": "orchestrator_west",
        "region_east": "orchestrator_east",
        "region_global": "orchestrator_global",
        "region_default": "orchestrator_main"
    }

    return region_map.get(region, "orchestrator_main")


# ============================================================
# FAILOVER ENGINE
# ============================================================

def failover(orchestrator: str) -> str:
    """
    If an orchestrator fails, redirect to backup.
    """

    failover_map = {
        "orchestrator_west": "orchestrator_main",
        "orchestrator_east": "orchestrator_main",
        "orchestrator_global": "orchestrator_main",
        "orchestrator_main": "orchestrator_backup"
    }

    return failover_map.get(orchestrator, "orchestrator_backup")


# ============================================================
# ANOMALY DETECTION
# ============================================================

def detect_anomalies(result: Dict[str, Any]):
    anomalies = []

    for claim_id, data in result.items():
        audit = data["audit"]
        prediction = data["prediction"]

        if audit["audit_score"] < 40:
            anomalies.append(f"Low audit score for claim {claim_id}")

        if prediction["denial_probability"] > 0.9:
            anomalies.append(f"High denial probability for claim {claim_id}")

        if prediction["underpayment_probability"] > 0.9:
            anomalies.append(f"High underpayment probability for claim {claim_id}")

    return anomalies


# ============================================================
# GLOBAL SAFETY ENGINE
# ============================================================

def safety_check():
    safety = control_tower_state["global_safety"]

    if safety["system_paused"]:
        return False

    if safety["throttle_enabled"]:
        # Placeholder throttle logic
        pass

    return True


# ============================================================
# RUN CONTROL TOWER PROCESS
# ============================================================

@router.post("/run/{clinic_id}")
def run_control_tower(clinic_id: str):
    if not safety_check():
        return {
            "status": "error",
            "message": "Global safety pause active"
        }

    clinic = orchestrator_state["clinics"].get(clinic_id)

    if not clinic:
        return {
            "status": "error",
            "message": "Clinic not registered"
        }

    claims = clinic["claims"]

    # Routing
    region = route_claim(clinic_id)
    orchestrator = balance_load(region)

    # Failover check (placeholder)
    if orchestrator == "orchestrator_backup":
        orchestrator = failover(orchestrator)

    # Run pipeline for each claim
    results = {}
    for claim_id, claim_data in claims.items():
        metadata = claim_data["metadata"]
        attachments = claim_data["attachments"]

        results[claim_id] = run_pipeline_for_claim(metadata, attachments)

    # Detect anomalies
    anomalies = detect_anomalies(results)
    control_tower_state["anomalies"].extend(anomalies)

    # Log alert if anomalies found
    if anomalies:
        control_tower_state["alerts"].append({
            "timestamp": datetime.now().isoformat(),
            "clinic_id": clinic_id,
            "anomalies": anomalies
        })

    return {
        "status": "success",
        "clinic_id": clinic_id,
        "region": region,
        "orchestrator": orchestrator,
        "results": results,
        "anomalies": anomalies
    }


# ============================================================
# GET CONTROL TOWER STATE
# ============================================================

@router.get("/state")
def get_state():
    return {
        "status": "success",
        "state": control_tower_state
    }


# ============================================================
# GET ALERTS
# ============================================================

@router.get("/alerts")
def get_alerts():
    return {
        "status": "success",
        "alerts": control_tower_state["alerts"]
    }


# ============================================================
# GET ANOMALIES
# ============================================================

@router.get("/anomalies")
def get_anomalies():
    return {
        "status": "success",
        "anomalies": control_tower_state["anomalies"]
    }
