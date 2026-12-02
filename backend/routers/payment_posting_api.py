from fastapi import APIRouter
from services.payment_posting_service import post_payment_from_era

router = APIRouter()

# Fake DB for demo — replace with your real DB later
db = {
    "ledger": {},
    "claim_status": {},
    "underpayments": {},
    "appeals": {},
    "timeline": {}
}

@router.post("/post-payment")
async def post_payment(era_claim: dict):
    return post_payment_from_era(era_claim, db)
