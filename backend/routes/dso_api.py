from fastapi import APIRouter, Depends
from ..db import SessionLocal
from ..models import Clinic
from .auth_api import get_current_user, require_role

router = APIRouter(prefix="/dso", tags=["DSO"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/clinics")
def list_clinics(token: str, db=Depends(get_db)):
    user = get_current_user(token, db)

    require_role(user, ["dso_owner"])

    clinics = db.query(Clinic).filter(Clinic.dso_id == user.dso_id).all()

    return {
        "status": "success",
        "clinics": [{"id": c.id, "name": c.name} for c in clinics]
    }
