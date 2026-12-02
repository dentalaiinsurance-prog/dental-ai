from fastapi import APIRouter
from services.appeal_service import generate_appeal_letter

router = APIRouter()

@router.post("/appeal")
async def appeal(claim_json: dict, issues: list):
    return {"letter": generate_appeal_letter(claim_json, issues)}
