from fastapi import APIRouter, UploadFile, File
from schemas.eob import EOBData, EOBServiceLine

router = APIRouter(prefix="/eob", tags=["eob"])

# In-memory EOB store (later: DB)
EOB_STORE = {}

def fake_extract_eob(pdf_bytes: bytes) -> EOBData:
    # Placeholder extraction logic
    return EOBData(
        claim_id="CLM-1001",
        carrier_id="CARR-001",
        total_charged=150.0,
        total_allowed=120.0,
        total_paid=100.0,
        adjustments="CO-45",
        services=[
            EOBServiceLine(
                cdt_code="D1110",
                charged_fee=95.0,
                allowed_fee=80.0,
                paid_amount=70.0,
                denial_reason=None
            ),
            EOBServiceLine(
                cdt_code="D0274",
                charged_fee=55.0,
                allowed_fee=40.0,
                paid_amount=30.0,
                denial_reason="Frequency limitation"
            )
        ]
    )

@router.post("/extract")
async def extract_eob(file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    eob = fake_extract_eob(pdf_bytes)
    EOB_STORE[eob.claim_id] = eob
    return {"status": "ok", "eob": eob}

@router.get("/{claim_id}")
async def get_eob(claim_id: str):
    eob = EOB_STORE.get(claim_id)
    if not eob:
        return {"status": "not_found", "claim_id": claim_id}
    return {"status": "ok", "eob": eob}
