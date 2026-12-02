from fastapi import APIRouter, File, UploadFile, Depends
from backend.carriers.detector import detect_carrier
from backend.auth.jwt import get_current_user

router = APIRouter(prefix="/carrier", tags=["Carrier Detection"])


@router.post("/detect")
async def detect_carrier_route(
    file: UploadFile = File(...),
    user=Depends(get_current_user)
):
    text = (await file.read()).decode("utf-8", errors="ignore")
    carrier = detect_carrier(text)
    return {"carrier": carrier}
