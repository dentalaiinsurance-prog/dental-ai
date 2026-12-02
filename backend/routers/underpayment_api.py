from fastapi import APIRouter
from services.underpayment_service import detect_underpayments

router = APIRouter()

@router.post("/underpayments")
async def underpayments(claim_json: dict):
    return detect_underpayments(claim_json)
