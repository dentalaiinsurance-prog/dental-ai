from fastapi import APIRouter, UploadFile, File
from services.era_service import parse_era_835

router = APIRouter()

@router.post("/era")
async def upload_era(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")
    return parse_era_835(text)
