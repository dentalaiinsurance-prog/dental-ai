from fastapi import APIRouter
from services.pdf_builder_service import build_pdf_packet
from services.portal_upload_service import upload_to_portal

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "claims": {},
    "eobs": {},
    "eras": {},
    "appeals": {},
    "ledger": {}
}

@router.post("/portal-upload")
async def portal_upload(data: dict):
    claim_number = data.get("claim_number")
    insurance = data.get("insurance")

    claim = db["claims"].get(claim_number, {})
    eob = db["eobs"].get(claim_number, {})
    era = db["eras"].get(claim_number, {})
    appeal = db["appeals"].get(claim_number, "")
    ledger = db["ledger"].get(claim_number, {})

    pdf_bytes = build_pdf_packet(claim, eob, era, appeal, ledger)

    result = upload_to_portal(claim_number, insurance, pdf_bytes)
    return result
