from fastapi import APIRouter
from pydantic import BaseModel

from backend.ai.claim_parser import parse_claim

router = APIRouter(
    prefix="/claims",
    tags=["Claim Parser"]
)


class ClaimTextRequest(BaseModel):
    text: str


@router.post("/parse")
def parse_claim_text(request: ClaimTextRequest):

    parsed_data = parse_claim(request.text)

    return {
        "success": True,
        "claim": parsed_data
    }