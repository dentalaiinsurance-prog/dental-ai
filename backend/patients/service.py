from sqlalchemy.orm import Session
from backend.db import models


def list_patients_for_clinic(user, db: Session):
    if user.active_clinic_id is None:
        return []

    return db.query(models.Patient).filter(
        models.Patient.clinic_id == user.active_clinic_id
    ).all()


def get_patient(patient_id: int, db: Session):
    return db.query(models.Patient).filter(models.Patient.id == patient_id).first()
