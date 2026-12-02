from fastapi import APIRouter
import os
import json

router = APIRouter()

CLAIMS_DIR = "processed_claims"


@router.get("/patient/{patient_name}")
def get_patient_history(patient_name: str):
    patient_name = patient_name.lower()
    history = []

    for filename in os.listdir(CLAIMS_DIR):
        if filename.endswith(".json"):
            path = os.path.join(CLAIMS_DIR, filename)
            with open(path, "r") as f:
                claim = json.load(f)

            parsed = claim["parsed"]
            patient = parsed.get("patient", "").lower()

            if patient_name in patient:
                history.append(claim)

    return {"patient": patient_name, "claims": history}
