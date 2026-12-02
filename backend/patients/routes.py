from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user

from backend.patients.schemas import PatientCreate, PatientResponse
from backend.patients.service import list_patients_for_clinic, get_patient

router = APIRouter(prefix="/patients", tags=["Patients"])


# ============================
# CREATE PATIENT
# ============================
@router.post("/create", response_model=PatientResponse)
def create_patient(
    data: PatientCreate,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.active_clinic_id is None:
        raise HTTPException(status_code=400, detail="No active clinic selected")

    patient = models.Patient(
        first_name=data.first_name,
        last_name=data.last_name,
        dob=data.dob,
        insurance_carrier=data.insurance_carrier,
        insurance_member_id=data.insurance_member_id,
        clinic_id=user.active_clinic_id
    )

    db.add(patient)
    db.commit()
    db.refresh(patient)

    return patient


# ============================
# LIST PATIENTS FOR CLINIC
# ============================
@router.get("/mine")
def list_my_patients(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return list_patients_for_clinic(user, db)


# ============================
# GET PATIENT DETAILS
# ============================
@router.get("/{patient_id}", response_model=PatientResponse)
def patient_details(patient_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    patient = get_patient(patient_id, db)

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return patient
