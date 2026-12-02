from sqlalchemy.orm import Session
from . import models, schemas

def create_patient(db: Session, patient: schemas.PatientCreate):
    db_patient = models.Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def create_claim(db: Session, claim: schemas.ClaimCreate):
    db_claim = models.Claim(**claim.dict())
    db.add(db_claim)
    db.commit()
    db.refresh(db_claim)
    return db_claim


def create_eob(db: Session, eob: schemas.EOBCreate):
    db_eob = models.EOB(**eob.dict())
    db.add(db_eob)
    db.commit()
    db.refresh(db_eob)
    return db_eob


def create_automation_result(db: Session, result: schemas.AutomationResultCreate):
    db_result = models.AutomationResult(**result.dict())
    db.add(db_result)
    db.commit()
    db.refresh(db_result)
    return db_result
