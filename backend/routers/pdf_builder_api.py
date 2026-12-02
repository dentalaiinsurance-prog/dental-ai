from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from services.pdf_builder_service import build_pdf_packet

router = APIRouter()

# Fake DB — replace with your real DB later
db = {
    "claims": {},
    "eobs": {},
    "eras": {},
    "appeals": {},
    "ledger": {}
}

@router.post("/pdf-packet")
async def generate_pdf_packet(data: dict):
    claim_number = data.get("claim_number")

    claim = db["claims"].get(claim_number, {})
    eob = db["eobs"].get(claim_number, {})
    era = db["eras"].get(claim_number, {})
    appeal = db["appeals"].get(claim_number, "")
    ledger = db["ledger"].get(claim_number, {})

    pdf_bytes = build_pdf_packet(claim, eob, era, appeal, ledger)

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=packet_{claim_number}.pdf"}
    )
