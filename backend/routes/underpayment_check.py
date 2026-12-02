from fastapi import APIRouter
from schemas.eob import EOBData
from services.underpayment_engine import check_underpayment

router = APIRouter(prefix="/underpayment", tags=["underpayment"])

@router.post("/check")
async def check_underpayment_route(eob: EOBData):
    result = check_underpayment(eob)
    return {
        "status": "ok",
        "underpayment": result
    }
