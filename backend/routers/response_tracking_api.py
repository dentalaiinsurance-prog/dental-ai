from fastapi import APIRouter
from services.response_tracking_service import record_insurance_response

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "responses": {},
    "claim_status": {},
    "timeline": {}
}

@router.post("/insurance-response")
async def insurance_response(data: dict):
    claim_number = data.get("claim_number")
    insurance = data.get("insurance")
    response_text = data.get("response")

    entry = record_insurance_response(claim_number, insurance, response_text, db)
    return entry
