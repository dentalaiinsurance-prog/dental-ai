from fastapi import APIRouter
from services.claim_prediction_service import predict_claim_outcome

router = APIRouter()

# Fake DB — replace with real DB later
db = {
    "claims": {}
}

@router.post("/predict")
async def predict(data: dict):
    claim_number = data.get("claim_number")

    claim = db["claims"].get(claim_number, {})
    insurance = claim.get("insurance", "Unknown")
    procedures = claim.get("procedures", [])

    prediction = predict_claim_outcome(claim, insurance, procedures)
    return prediction
