from fastapi import APIRouter
from typing import Dict, Any
from datetime import datetime

from .ai_global_control_tower_api import control_tower_state
from .ai_autonomous_orchestrator_api import orchestrator_state
from .ai_autonomous_pipeline_api import run_pipeline_for_claim

router = APIRouter(prefix="/ai-globalbrain", tags=["AI Global Brain"])

# ============================================================
# GLOBAL BRAIN STATE
# ============================================================

global_brain_state: Dict[str, Any] = {
    "learning_log": [],
    "improvements": {
        "routing": {},
        "load_balancing": {},
        "failover": {},
        "prediction": {},
        "auto_fix": {},
        "auto_submit": {},
        "safety": {},
        "risk": {},
        "anomaly_detection": {}
    },
    "global_insights": []
}


# ============================================================
# LEARNING ENGINE
# ============================================================

def learn_from_anomalies():
    anomalies = control_tower_state.get("anomalies", [])
    insights = []

    for anomaly in anomalies:
        if "denial" in anomaly.lower():
            insights.append("High denial anomaly rate — improve denial prediction rules.")
        if "underpayment" in anomaly.lower():
            insights.append("High underpayment anomaly rate — improve underpayment prediction rules.")
        if "audit score" in anomaly.lower():
            insights.append("Low audit score anomalies — improve auto-fix rules.")

    return insights


def learn_from_alerts():
    alerts = control_tower_state.get("alerts", [])
    insights = []

    for alert in alerts:
        anomalies = alert.get("anomalies", [])
        for anomaly in anomalies:
            if "high denial" in anomaly.lower():
                insights.append("Alert: strengthen denial auto-fix logic.")
            if "high underpayment" in anomaly.lower():
                insights.append("Alert: strengthen underpayment auto-fix logic.")

    return insights


def learn_from_pipelines():
    insights = []

    for clinic_id, clinic_data in orchestrator_state.get("clinics", {}).items():
        history = clinic_data.get("history", {})
        for timestamp, results in history.items():
            for claim_id, data in results.items():
                audit = data["audit"]
                prediction = data["prediction"]

                if audit["audit_score"] < 50:
                    insights.append("Pipeline: improve documentation auto-fix rules.")

                if prediction["denial_probability"] > 0.8:
                    insights.append("Pipeline: improve denial prediction model.")

                if prediction["underpayment_probability"] > 0.8:
                    insights.append("Pipeline: improve underpayment prediction model.")

    return insights


def learn_from_global_kpis():
    kpis = orchestrator_state.get("global_kpis", {})
    insights = []

    if kpis.get("total_denial_resolutions", 0) > 50:
        insights.append("KPI: high denial volume — improve denial auto-fix and auto-submit.")

    if kpis.get("total_underpayment_recoveries", 0) > 50:
        insights.append("KPI: high underpayment volume — improve underpayment auto-fix and auto-submit.")

    if kpis.get("total_issues_fixed", 0) > 500:
        insights.append("KPI: high issue volume — expand auto-fix rules.")

    return insights


# ============================================================
# IMPROVEMENT ENGINE
# ============================================================

def generate_improvements(insights: list):
    improvements = global_brain_state["improvements"]

    for insight in insights:
        if "denial" in insight.lower():
            improvements["prediction"]["denial"] = "Improved denial prediction heuristics."
            improvements["auto_fix"]["denial"] = "Enhanced denial auto-fix rules."
        if "underpayment" in insight.lower():
            improvements["prediction"]["underpayment"] = "Improved underpayment prediction heuristics."
            improvements["auto_fix"]["underpayment"] = "Enhanced underpayment auto-fix rules."
        if "documentation" in insight.lower():
            improvements["auto_fix"]["documentation"] = "Improved documentation auto-fix rules."
        if "routing" in insight.lower():
            improvements["routing"]["rules"] = "Improved global routing logic."
        if "load" in insight.lower():
            improvements["load_balancing"]["rules"] = "Improved load balancing logic."
        if "failover" in insight.lower():
            improvements["failover"]["rules"] = "Improved failover logic."

    return improvements


# ============================================================
# RUN GLOBAL BRAIN
# ============================================================

@router.post("/run")
def run_global_brain():
    insights = []

    insights.extend(learn_from_anomalies())
    insights.extend(learn_from_alerts())
    insights.extend(learn_from_pipelines())
    insights.extend(learn_from_global_kpis())

    improvements = generate_improvements(insights)

    global_brain_state["learning_log"].append({
        "timestamp": datetime.now().isoformat(),
        "insights": insights,
        "improvements": improvements
    })

    global_brain_state["global_insights"] = insights

    return {
        "status": "success",
        "insights": insights,
        "improvements": improvements
    }


# ============================================================
# GET GLOBAL BRAIN STATE
# ============================================================

@router.get("/state")
def get_state():
    return {
        "status": "success",
        "state": global_brain_state
    }
