from fastapi import APIRouter, UploadFile, File
import tempfile
import os

from backend.services.claim_pipeline import process_claim

router = APIRouter(
    prefix="/pipeline",
    tags=["Claim Pipeline"]
)


@router.post("/process")
async def process_claim_document(
    user_id: int,
    file: UploadFile = File(...)
):

    suffix = os.path.splitext(file.filename)[1]

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix
    ) as temp_file:

        contents = await file.read()

        temp_file.write(contents)

        temp_path = temp_file.name

    try:

        result = process_claim(
            pdf_path=temp_path,
            user_id=user_id,
            file_name=file.filename
        )

        return {
            "success": True,
            "result": result
        }

    finally:

        if os.path.exists(temp_path):
            os.unlink(temp_path)