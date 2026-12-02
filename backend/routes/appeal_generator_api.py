from fastapi import APIRouter
from pydantic import BaseModel

from backend.ai.appeal_generator import (
    generate_appeal
)

router = APIRouter(
    prefix="/appeals",
    tags=["Appeals"]
)


class AppealRequest(BaseModel):

    claim_data: dict

    underpayment_data: dict


@router.post("/generate")
def create_appeal(request: AppealRequest):

    appeal = generate_appeal(
        request.claim_data,
        request.underpayment_data
    )

    return {
        "success": True,
        "appeal_letter": appeal
    }