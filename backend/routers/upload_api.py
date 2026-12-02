from fastapi import APIRouter, UploadFile, File
import uuid
import os

router = APIRouter()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post("/insurance-card")
async def upload_insurance_card(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    extension = file.filename.split(".")[-1]
    save_path = f"{UPLOAD_FOLDER}/{file_id}.{extension}"

    with open(save_path, "wb") as f:
        f.write(await file.read())

    return {
        "file_id": file_id,
        "file_path": save_path
    }
