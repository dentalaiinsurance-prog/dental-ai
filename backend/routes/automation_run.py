from fastapi import APIRouter
from services.automation_engine import run_full_automation

router = APIRouter(prefix="/automation", tags=["automation"])

@router.post("/run/{claim_id}")
async def automation_run(claim_id: str):
    return run_full_automation(claim_id)
