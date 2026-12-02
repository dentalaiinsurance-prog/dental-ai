from fastapi import APIRouter, UploadFile, File
import os
import shutil
import uuid
import json

from process_eob import process_eob
from denial_prediction import predict_denial

router = APIRouter()

UPLOAD_DIR = "uploads"
CLAIMS_DIR = "processed_claims"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(CLAIMS_DIR, exist_ok=True)


@router.post("/bulk/process")
async def bulk_process(files: list[UploadFile] = File(...)):
    results = []

    for file in files:
        ext = os.path.splitext(file.filename)[1].lower()
        if ext != ".pdf":
            results.append({"file": file.filename, "error": "Only PDF files allowed"})
            continue

        temp_name = f"{uuid.uuid4()}.pdf"
        temp_path = os.path.join(UPLOAD_DIR, temp_name)

        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process EOB
        try:
            eob = process_eob(temp_path)
            denial = predict_denial(
                claim=eob["parsed"],
                rules=[],
                underpayments=[eob["underpayment"]] if eob["underpayment"]["is_underpaid"] else []
            )

            # Save claim
            claim_id = eob["parsed"].get("claim_id", uuid.uuid4().hex)
            save_path = os.path.join(CLAIMS_DIR, f"{claim_id}.json")

            with open(save_path, "w") as f:
                json.dump(
                    {
                        "parsed": eob["parsed"],
                        "timeline": eob["timeline"],
                        "underpayment": eob["underpayment"],
                        "denial_prediction": denial,
                    },
                    f,
                    indent=2,
                )

            results.append({
                "file": file.filename,
                "claim_id": claim_id,
                "status": "processed"
            })

        except Exception as e:
            results.append({
                "file": file.filename,
                "error": str(e)
            })

        # Cleanup
        try:
            os.remove(temp_path)
        except:
            pass

    return {"results": results}
