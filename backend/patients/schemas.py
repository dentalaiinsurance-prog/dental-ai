from pydantic import BaseModel
from datetime import date
from typing import Optional


class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    dob: Optional[date] = None
    insurance_carrier: Optional[str] = None
    insurance_member_id: Optional[str] = None


class PatientResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    dob: Optional[date]
    insurance_carrier: Optional[str]
    insurance_member_id: Optional[str]

    class Config:
        orm_mode = True
