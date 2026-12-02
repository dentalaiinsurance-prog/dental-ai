from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from datetime import datetime
import os
import shutil

from ..db import SessionLocal
from ..models import Insurance
from .auth_api import get_current_user, require_role

router = APIRouter(prefix="/insurance-ocr", tags=["Insurance OCR"])

UPLOAD_DIR = "uploaded_insurance_cards"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/extract")
def extract_insurance(token: str, file: UploadFile = File(...), db=Depends(get_db)):
    user = get_current_user(token, db)
    require_role(user, ["biller", "clinic_admin", "doctor", "dso_owner"])

    file_path = os.path.join(
        UPLOAD_DIR,
        f"INS_{user.id}_{datetime.utcnow().timestamp()}.png"
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    payer_name = "Sample Payer"
    plan_name = "Sample PPO Plan"
    subscriber_id = "ABC123456"
    group_number = "GRP7890"

    insurance = Insurance(
        name=payer_name,
        plan_name=plan_name,
    )
    db.add(insurance)
    db.commit()
    db.refresh(insurance)

    return {
        "status": "success",
        "file_path": file_path,
        "payer_name": payer_name,
        "plan_name": plan_name,
        "subscriber_id": subscriber_id,
        "group_number": group_number,
        "insurance_id": insurance.id,
    }
