from fastapi import APIRouter
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData
from services.rules_engine import run_rules

router = APIRouter(prefix="/rules", tags=["rules"])

@router.post("/run")
async def run_rules_engine(claim: ClaimIntake, eob: EOBData):
    violations = run_rules(claim, eob)
    return {
        "status": "ok",
        "violations": violations
    }
