from fastapi import APIRouter, HTTPException
from automation.batch_engine import batch_automation_engine

router = APIRouter(prefix="/automation", tags=["Batch Automation"])


@router.post("/batch/{clinic_id}")
def run_batch(clinic_id: str, payload: dict):
    claim_ids = payload.get("claim_ids")

    if not claim_ids or not isinstance(claim_ids, list):
        raise HTTPException(status_code=400, detail="claim_ids must be a list")

    try:
        result = batch_automation_engine.run_batch(clinic_id, claim_ids)
        return {
            "status": "success",
            "batch": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
