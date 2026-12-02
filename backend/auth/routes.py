from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models

from backend.auth.schemas import (
    UserRegister,
    UserLogin,
    Token,
    UserResponse,
    EmailVerification,
    PasswordResetRequest,
    PasswordResetSubmit,
    InviteAccept
)

from backend.auth.hashing import hash_password, verify_password
from backend.auth.jwt import (
    create_access_token,
    create_refresh_token,
    get_current_user,
    decode_refresh_token
)

from backend.auth.email import (
    generate_token,
    send_verification_email,
    send_password_reset_email
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


# ============================
# REGISTER USER
# ============================
@router.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = hash_password(user.password)
    token = generate_token()

    new_user = models.User(
        email=user.email,
        hashed_password=hashed,
        verification_token=token,
        is_verified=False,
        role="user"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    send_verification_email(user.email, token)

    return {"message": "User registered. Verification email sent."}


# ============================
# LOGIN USER
# ============================
@router.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not db_user.is_verified:
        raise HTTPException(status_code=403, detail="Email not verified")

    access = create_access_token({"sub": db_user.email})
    refresh = create_refresh_token({"sub": db_user.email})

    return Token(access_token=access, refresh_token=refresh)


# ============================
# REFRESH TOKEN
# ============================
@router.post("/refresh", response_model=Token)
def refresh_token(refresh_token: str):
    payload = decode_refresh_token(refresh_token)
    email = payload.get("sub")

    if not email:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    access = create_access_token({"sub": email})
    new_refresh = create_refresh_token({"sub": email})

    return Token(access_token=access, refresh_token=new_refresh)


# ============================
# EMAIL VERIFICATION
# ============================
@router.post("/verify")
def verify_email(data: EmailVerification, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.verification_token == data.token).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid verification token")

    user.is_verified = True
    user.verification_token = None
    db.commit()

    return {"message": "Email verified successfully"}


# ============================
# PASSWORD RESET REQUEST
# ============================
@router.post("/reset/request")
def request_password_reset(data: PasswordResetRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()

    if not user:
        raise HTTPException(status_code=404, detail="Email not found")

    token = generate_token()
    user.reset_token = token
    db.commit()

    send_password_reset_email(data.email, token)

    return {"message": "Password reset email sent"}


# ============================
# PASSWORD RESET SUBMIT
# ============================
@router.post("/reset/submit")
def submit_password_reset(data: PasswordResetSubmit, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.reset_token == data.token).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid reset token")

    user.hashed_password = hash_password(data.new_password)
    user.reset_token = None
    db.commit()

    return {"message": "Password updated successfully"}


# ============================
# ACCEPT CLINIC INVITE
# ============================
@router.post("/invite/accept")
def accept_invite(data: InviteAccept, user=Depends(get_current_user), db: Session = Depends(get_db)):
    invite = db.query(models.ClinicInvite).filter(models.ClinicInvite.token == data.token).first()

    if not invite:
        raise HTTPException(status_code=400, detail="Invalid invite token")

    link = models.UserClinicLink(
        user_id=user.id,
        clinic_id=invite.clinic_id,
        role=invite.role
    )

    db.add(link)
    db.commit()

    user.active_clinic_id = invite.clinic_id
    db.commit()

    db.delete(invite)
    db.commit()

    return {"message": "Invite accepted", "clinic_id": invite.clinic_id}


# ============================
# GET CURRENT USER
# ============================
@router.get("/me", response_model=UserResponse)
def get_me(user=Depends(get_current_user)):
    return user
