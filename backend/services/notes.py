from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Patient, ClinicalNote
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def generate_notes_for_patient(patient_id: str) -> Dict[str, Any]:
    """
    Generates clinical notes for a patient AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real clinical notes generator endpoint
    # ---------------------------------------
    payload = {"patient_id": patient_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/clinical/generate", json=payload)
        notes_data = r.json()

    # ---------------------------------------
    # 2. Write clinical notes into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    patient = db.query(Patient).filter(Patient.id == int(patient_id)).first()
    if patient:

        # Extract generated note text
        content = notes_data.get("content", "")

        # Create ClinicalNote record
        note_record = ClinicalNote(
            patient_id=patient.id,
            content=content,
        )
        db.add(note_record)

        db.commit()
        db.refresh(note_record)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "clinical_notes",
        "patient_id": patient_id,
        "status": "completed",
        "response": notes_data
    }
