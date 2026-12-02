from fastapi import APIRouter
from services.claim_analytics_service import generate_claim_analytics

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "claims": {},
    "claim_status": {},
    "underpayments": {},
    "responses": {}
}

@router.get("/analytics")
async def analytics():
    return generate_claim_analytics(db)
