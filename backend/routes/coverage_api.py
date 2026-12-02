from fastapi import APIRouter, Depends
from db.database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter(prefix="/coverage", tags=["coverage"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/check")
def check_coverage(patient_id: int, db: Session = Depends(get_db)):
    return {"patient_id": patient_id, "coverage": "Active"}
