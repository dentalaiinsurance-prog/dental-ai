from fastapi import APIRouter
from services.resubmission_service import build_resubmission_packet

router = APIRouter()

# Fake DB — replace with your real DB later
db = {
    "claims": {},
    "eobs": {},
    "eras": {},
    "appeals": {},
    "ledger": {}
}

@router.post("/resubmission")
async def create_resubmission_packet(data: dict):
    claim_number = data.get("claim_number")

    claim = db["claims"].get(claim_number, {})
    eob = db["eobs"].get(claim_number, {})
    era = db["eras"].get(claim_number, {})
    appeal = db["appeals"].get(claim_number, "")
    ledger = db["ledger"].get(claim_number, {})

    packet = build_resubmission_packet(claim, eob, era, appeal, ledger)
    return packet
