from pydantic import BaseModel
from typing import Optional

class CarrierAnalysis(BaseModel):
    carrier_id: str
    claim_id: str
    risk_score: float
    predicted_outcome: str
    notes: Optional[str] = None
