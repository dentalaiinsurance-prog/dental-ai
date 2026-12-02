from fastapi import APIRouter
from services.claim_status_service import ClaimStatusService

router = APIRouter()
service = ClaimStatusService()

@router.post("/update")
async def update_status(claim_id: str, status: str):
    return service.update_status(claim_id, status)

@router.get("/history")
async def get_history(claim_id: str):
    return service.get_history(claim_id)
