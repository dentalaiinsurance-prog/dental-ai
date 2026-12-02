from fastapi import APIRouter
from eob_extraction import extract_eob_from_pdf

router = APIRouter(prefix="/eob", tags=["eob"])

@router.post("/extract")
async def extract_eob(file_path: str):
    try:
        data = extract_eob_from_pdf(file_path)
        return {"status": "ok", "eob": data}
    except Exception as e:
        return {"status": "error", "message": str(e)}
