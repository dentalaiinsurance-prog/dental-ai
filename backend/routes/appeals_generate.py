from fastapi import APIRouter
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData
from schemas.underpayment import UnderpaymentResult
from services.appeals_engine import generate_appeal_letter

router = APIRouter(prefix="/appeals", tags=["appeals"])

@router.post("/generate")
async def generate_appeal(claim: ClaimIntake, eob: EOBData, underpayment: UnderpaymentResult):
    letter = generate_appeal_letter(claim, eob, underpayment)
    return {
        "status": "ok",
        "appeal": letter
    }
