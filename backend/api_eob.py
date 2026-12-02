from fastapi import APIRouter, UploadFile, File
import shutil
import uuid
import os
import json

from process_eob import process_eob
from denial_prediction import predict_denial

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

CLAIMS_DIR = "processed_claims"
os.makedirs(CLAIMS_DIR, exist_ok=True)


@router.post("/eob/process")
async def process_eob_endpoint(file: UploadFile = File(...)):
    # 1. Save uploaded PDF to disk
    ext = os.path.splitext(file.filename)[1].lower()
    if ext != ".pdf":
        return {"error": "Only PDF files are supported."}

    temp_name = f"{uuid.uuid4()}.pdf"
    temp_path = os.path.join(UPLOAD_DIR, temp_name)

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 2. Run full EOB pipeline
    result = process_eob(temp_path)

    # 3. Run denial prediction
    denial = predict_denial(
        claim=result["parsed"],
        rules=[],
        underpayments=[result["underpayment"]] if result["underpayment"]["is_underpaid"] else []
    )

    # 4. Save processed claim to disk
    claim_id = result["parsed"].get("claim_id", "unknown")
    save_path = os.path.join(CLAIMS_DIR, f"{claim_id}.json")

    with open(save_path, "w") as f:
        json.dump(
            {
                "parsed": result["parsed"],
                "timeline": result["timeline"],
                "underpayment": result["underpayment"],
                "denial_prediction": denial,
            },
            f,
            indent=2,
        )

    # 5. Clean up temp file
    try:
        os.remove(temp_path)
    except OSError:
        pass

    # 6. Return combined response
    return {
        "eob": result,
        "denial_prediction": denial
    }
