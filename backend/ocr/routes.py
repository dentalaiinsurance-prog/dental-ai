from fastapi import APIRouter, UploadFile, File

from backend.ocr.extract import (
    extract_text_from_pdf,
    extract_text_from_image
)

router = APIRouter(
    prefix="/ocr",
    tags=["OCR"]
)


@router.post("/extract")
async def ocr_extract(
    file: UploadFile = File(...)
):
    try:

        file_bytes = await file.read()

        filename = file.filename.lower()

        if filename.endswith(".pdf"):

            text = extract_text_from_pdf(
                file_bytes
            )

        elif filename.endswith(
            (
                ".png",
                ".jpg",
                ".jpeg"
            )
        ):

            text = extract_text_from_image(
                file_bytes
            )

        else:

            return {
                "success": False,
                "error": "Unsupported file type"
            }

        return {
            "success": True,
            "text": text
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }