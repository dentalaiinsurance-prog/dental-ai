from pydantic import BaseModel
from typing import Optional, List

class ServiceLine(BaseModel):
    cdt_code: str
    tooth: Optional[str] = None
    surface: Optional[str] = None
    fee: float

class ClaimIntake(BaseModel):
    claim_id: str
    patient_id: str
    provider_id: str
    carrier_id: str
    date_of_service: str
    services: List[ServiceLine]
    notes: Optional[str] = None
