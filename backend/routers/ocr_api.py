from fastapi import APIRouter, UploadFile, File
import pytesseract
from PIL import Image
import uuid
import os

router = APIRouter()

OCR_UPLOAD_FOLDER = "ocr_uploads"
os.makedirs(OCR_UPLOAD_FOLDER, exist_ok=True)

@router.post("/extract-text")
async def extract_text(file: UploadFile = File(...)):
    # Save uploaded image
    file_id = str(uuid.uuid4())
    extension = file.filename.split(".")[-1]
    save_path = f"{OCR_UPLOAD_FOLDER}/{file_id}.{extension}"

    with open(save_path, "wb") as f:
        f.write(await file.read())

    # Open image with PIL
    image = Image.open(save_path)

    # Run OCR
    extracted_text = pytesseract.image_to_string(image)

    return {
        "file_id": file_id,
        "file_path": save_path,
        "extracted_text": extracted_text
    }
