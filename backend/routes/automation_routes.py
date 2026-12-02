from fastapi import APIRouter
from automation import run_full_automation

router = APIRouter(prefix="/automation", tags=["automation"])

@router.get("/run/{claim_id}")
async def run_automation(claim_id: str):
    try:
        result = run_full_automation(claim_id)
        return {"status": "ok", **result}
    except Exception as e:
        return {"status": "error", "message": str(e)}
