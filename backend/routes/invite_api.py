from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from ..db import SessionLocal
from ..models import User, Clinic
from .auth_api import (
    hash_password,
    generate_verification_code,
    send_verification_email,
    get_current_user,
    require_role
)

router = APIRouter(prefix="/invite", tags=["Invite"])

class InviteRequest(BaseModel):
    email: str
    role: str
    clinic_id: int


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/user")
def invite_user(request: InviteRequest, token: str, db=Depends(get_db)):
    inviter = get_current_user(token, db)

    require_role(inviter, ["dso_owner"])

    clinic = db.query(Clinic).filter(Clinic.id == request.clinic_id).first()
    if not clinic or clinic.dso_id != inviter.dso_id:
        raise HTTPException(status_code=403, detail="Clinic does not belong to your DSO")

    existing = db.query(User).filter(User.email == request.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    code = generate_verification_code()

    user = User(
        email=request.email,
        password_hash=hash_password("temp1234"),
        role=request.role,
        dso_id=inviter.dso_id,
        clinic_id=request.clinic_id,
        is_verified=False,
        verification_code=code,
    )

    db.add(user)
    db.commit()

    send_verification_email(request.email, code)

    return {"status": "success", "message": "User invited. They must verify email."}
