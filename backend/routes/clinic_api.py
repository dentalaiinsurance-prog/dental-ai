from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.models.clinic import Clinic

router = APIRouter(
    prefix="/clinics",
    tags=["Clinics"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_clinic(
    clinic: dict,
    db: Session = Depends(get_db)
):
    new_clinic = Clinic(
        name=clinic["name"],
        address=clinic.get("address"),
        phone=clinic.get("phone"),
        email=clinic.get("email")
    )

    db.add(new_clinic)
    db.commit()
    db.refresh(new_clinic)

    return {
        "id": new_clinic.id,
        "name": new_clinic.name,
        "address": new_clinic.address,
        "phone": new_clinic.phone,
        "email": new_clinic.email
    }


@router.get("/")
def list_clinics(
    db: Session = Depends(get_db)
):
    clinics = db.query(Clinic).all()

    return [
        {
            "id": c.id,
            "name": c.name,
            "address": c.address,
            "phone": c.phone,
            "email": c.email
        }
        for c in clinics
    ]


@router.get("/{clinic_id}")
def get_clinic(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    clinic = (
        db.query(Clinic)
        .filter(Clinic.id == clinic_id)
        .first()
    )

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    return {
        "id": clinic.id,
        "name": clinic.name,
        "address": clinic.address,
        "phone": clinic.phone,
        "email": clinic.email
    }


@router.put("/{clinic_id}")
def update_clinic(
    clinic_id: int,
    clinic_data: dict,
    db: Session = Depends(get_db)
):
    clinic = (
        db.query(Clinic)
        .filter(Clinic.id == clinic_id)
        .first()
    )

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    clinic.name = clinic_data.get(
        "name",
        clinic.name
    )

    clinic.address = clinic_data.get(
        "address",
        clinic.address
    )

    clinic.phone = clinic_data.get(
        "phone",
        clinic.phone
    )

    clinic.email = clinic_data.get(
        "email",
        clinic.email
    )

    db.commit()
    db.refresh(clinic)

    return {
        "message": "Clinic updated",
        "id": clinic.id
    }


@router.delete("/{clinic_id}")
def delete_clinic(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    clinic = (
        db.query(Clinic)
        .filter(Clinic.id == clinic_id)
        .first()
    )

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    db.delete(clinic)
    db.commit()

    return {
        "message": "Clinic deleted"
    }