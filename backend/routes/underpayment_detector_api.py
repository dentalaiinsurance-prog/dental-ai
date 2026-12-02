from fastapi import APIRouter
from pydantic import BaseModel

from backend.ai.underpayment_detector import (
    detect_underpayment
)

router = APIRouter(
    prefix="/underpayment",
    tags=["Underpayment Detection"]
)


class ClaimRequest(BaseModel):

    total_allowed_amount: float

    total_paid_amount: float


@router.post("/analyze")
def analyze_claim(request: ClaimRequest):

    result = detect_underpayment(
        request.dict()
    )

    return {
        "success": True,
        "analysis": result
    }