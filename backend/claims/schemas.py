from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class ClaimBase(BaseModel):
    patient_id: int
    status: str


class ClaimCreate(BaseModel):
    patient_id: int


class ClaimResponse(BaseModel):
    id: int
    patient_id: int
    status: str
    created_at: datetime

    class Config:
        orm_mode = True


class EOBResponse(BaseModel):
    id: int
    raw_text: str
    extracted_data: str
    created_at: datetime

    class Config:
        orm_mode = True


class AutomationResultResponse(BaseModel):
    id: int
    result_type: str
    details: str
    created_at: datetime

    class Config:
        orm_mode = True


class ClaimDetailResponse(BaseModel):
    claim: ClaimResponse
    eobs: List[EOBResponse]
    automation_results: List[AutomationResultResponse]
