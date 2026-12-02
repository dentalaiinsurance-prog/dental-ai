from fastapi import APIRouter
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData
from services.carrier_ai_engine import analyze_carrier_behavior

router = APIRouter(prefix="/carrier", tags=["carrier"])

@router.post("/analyze")
async def analyze_carrier(claim: ClaimIntake, eob: EOBData = None):
    result = analyze_carrier_behavior(claim, eob)
    return {
        "status": "ok",
        "carrier_analysis": result
    }
