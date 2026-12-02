from fastapi import APIRouter, HTTPException
from automation.engine_router import automation_engine_router

router = APIRouter(prefix="/automation", tags=["Automation Engine"])


# ============================================================
# RUN AUTOMATION FOR CLAIM
# ============================================================

@router.post("/run/{clinic_id}/{claim_id}")
def run_automation(clinic_id: str, claim_id: str):
    try:
        result = automation_engine_router.run_claim_automation(clinic_id, claim_id)
        return {
            "status": "success",
            "automation": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================
# GET AUTOMATION PROFILE FOR CLINIC
# ============================================================

@router.get("/profile/{clinic_id}")
def get_profile(clinic_id: str):
    try:
        profile = automation_engine_router.build_profile(clinic_id)
        return {
            "status": "success",
            "profile": profile
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
