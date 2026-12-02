from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.auth.email import generate_token, send_email
from backend.auth.schemas import ClinicCreate, InviteCreate, InviteAccept

router = APIRouter(prefix="/clinic", tags=["Clinics"])


# ============================
# CREATE CLINIC
# ============================
@router.post("/create")
def create_clinic(data: ClinicCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    clinic = models.Clinic(name=data.name)
    db.add(clinic)
    db.commit()
    db.refresh(clinic)

    # Owner link
    link = models.UserClinicLink(
        user_id=user.id,
        clinic_id=clinic.id,
        role="owner"
    )
    db.add(link)
    db.commit()

    # Set active clinic
    user.active_clinic_id = clinic.id
    db.commit()

    return {"message": "Clinic created", "clinic_id": clinic.id}


# ============================
# LIST CLINICS FOR USER
# ============================
@router.get("/mine")
def list_my_clinics(user=Depends(get_current_user), db: Session = Depends(get_db)):
    links = db.query(models.UserClinicLink).filter(models.UserClinicLink.user_id == user.id).all()
    return [
        {
            "clinic_id": l.clinic_id,
            "role": l.role
        }
        for l in links
    ]


# ============================
# SWITCH ACTIVE CLINIC
# ============================
@router.post("/switch/{clinic_id}")
def switch_clinic(clinic_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    link = db.query(models.UserClinicLink).filter(
        models.UserClinicLink.user_id == user.id,
        models.UserClinicLink.clinic_id == clinic_id
    ).first()

    if not link:
        raise HTTPException(status_code=403, detail="You do not belong to this clinic")

    user.active_clinic_id = clinic_id
    db.commit()

    return {"message": "Active clinic switched", "clinic_id": clinic_id}


# ============================
# INVITE STAFF
# ============================
@router.post("/invite")
def invite_staff(data: InviteCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    if user.active_clinic_id is None:
        raise HTTPException(status_code=400, detail="No active clinic selected")

    token = generate_token()

    invite = models.ClinicInvite(
        email=data.email,
        clinic_id=user.active_clinic_id,
        role=data.role,
        token=token
    )

    db.add(invite)
    db.commit()

    send_email(
        to=data.email,
        subject="Clinic Invite",
        body=f"You have been invited to join clinic {user.active_clinic_id}. Use this token: {token}"
    )

    return {"message": "Invite sent"}


# ============================
# ACCEPT INVITE
# ============================
@router.post("/invite/accept")
def accept_invite(data: InviteAccept, user=Depends(get_current_user), db: Session = Depends(get_db)):
    invite = db.query(models.ClinicInvite).filter(models.ClinicInvite.token == data.token).first()

    if not invite:
        raise HTTPException(status_code=400, detail="Invalid invite token")

    # Create link
    link = models.UserClinicLink(
        user_id=user.id,
        clinic_id=invite.clinic_id,
        role=invite.role
    )

    db.add(link)
    db.commit()

    # Set active clinic
    user.active_clinic_id = invite.clinic_id
    db.commit()

    # Delete invite
    db.delete(invite)
    db.commit()

    return {"message": "Invite accepted", "clinic_id": invite.clinic_id}
