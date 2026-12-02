from fastapi import APIRouter
from services.pdf_builder_service import build_pdf_packet
from services.send_packet_service import send_packet_email

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "claims": {},
    "eobs": {},
    "eras": {},
    "appeals": {},
    "ledger": {}
}

@router.post("/send-packet")
async def send_packet(data: dict):
    claim_number = data.get("claim_number")
    to_address = data.get("to_address")

    claim = db["claims"].get(claim_number, {})
    eob = db["eobs"].get(claim_number, {})
    era = db["eras"].get(claim_number, {})
    appeal = db["appeals"].get(claim_number, "")
    ledger = db["ledger"].get(claim_number, {})

    pdf_bytes = build_pdf_packet(claim, eob, era, appeal, ledger)

    result = send_packet_email(pdf_bytes, claim_number, to_address)
    return result
