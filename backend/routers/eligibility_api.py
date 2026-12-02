from fastapi import APIRouter
from services.eligibility_service import check_eligibility

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "patients": {},
    "insurance": {}
}

@router.post("/eligibility")
async def eligibility(data: dict):
    patient_id = data.get("patient_id")
    insurance_id = data.get("insurance_id")

    patient = db["patients"].get(patient_id, {})
    insurance = db["insurance"].get(insurance_id, {})

    result = check_eligibility(patient, insurance)
    return result
