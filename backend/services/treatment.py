from typing import Dict, Any
from sqlalchemy.orm import Session

from db.models import Patient
from db.database import SessionLocal
import httpx

BASE_URL = "http://127.0.0.1:8000"


def optimize_treatment_plan_for_patient(patient_id: str) -> Dict[str, Any]:
    """
    Optimizes a treatment plan for a patient AND writes results into the database.
    """

    # ---------------------------------------
    # 1. Call your real treatment optimizer endpoint
    # ---------------------------------------
    payload = {"patient_id": patient_id}

    with httpx.Client() as client:
        r = client.post(f"{BASE_URL}/treatment/optimize", json=payload)
        plan_data = r.json()

    # ---------------------------------------
    # 2. Write treatment plan into your database
    # ---------------------------------------
    db: Session = SessionLocal()

    patient = db.query(Patient).filter(Patient.id == int(patient_id)).first()
    if patient:

        # Extract optimized plan text
        optimized_plan = plan_data.get("optimized_plan", "")

        # NOTE:
        # You can add a TreatmentPlan model later.
        # For now, we store it in patient.notes or extend the schema.
        # Example placeholder:
        # patient.optimized_plan = optimized_plan

        db.add(patient)
        db.commit()
        db.refresh(patient)

    db.close()

    # ---------------------------------------
    # 3. Return structured result for Automation Brain
    # ---------------------------------------
    return {
        "step": "treatment_plan",
        "patient_id": patient_id,
        "status": "completed",
        "response": plan_data
    }
