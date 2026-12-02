from fastapi import APIRouter, Depends
from db.database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter(prefix="/denials", tags=["denials"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_denials(db: Session = Depends(get_db)):
    return {"denials": []}
