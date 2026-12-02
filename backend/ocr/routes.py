from fastapi import APIRouter, UploadFile, File
from backend.ocr.extract import extract_text_from_pdf

router = APIRouter(
    prefix="/ocr",
    tags=["OCR"]
)

@router.post("/extract")
async def ocr_extract(
    file: UploadFile = File(...)
):
    try:
        pdf_bytes = await file.read()

        text = extract_text_from_pdf(pdf_bytes)

        return {
            "success": True,
            "text": text
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }