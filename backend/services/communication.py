from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Patient, Communication
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def send_automation_notifications_for_patient(patient_id: str) -> Dict[str, Any]:
    """
    Sends automated notifications for a patient AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real communication endpoint
    # ---------------------------------------
    payload = {"patient_id": patient_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/communication/send", json=payload)
        comm_data = r.json()

    # ---------------------------------------
    # 2. Write communication record into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    patient = db.query(Patient).filter(Patient.id == int(patient_id)).first()
    if patient:

        # Extract message content and channel
        message = comm_data.get("message", "")
        channel = comm_data.get("channel", "unknown")

        # Create Communication record
        comm_record = Communication(
            patient_id=patient.id,
            message=message,
            channel=channel,
        )
        db.add(comm_record)

        db.commit()
        db.refresh(comm_record)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "communications",
        "patient_id": patient_id,
        "status": "completed",
        "response": comm_data
    }
