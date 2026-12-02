from pydantic import BaseModel
from datetime import datetime

class PatientBase(BaseModel):
    name: str
    dob: str
    member_id: str
    phone: str
    email: str

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int
    class Config:
        orm_mode = True


class ClaimBase(BaseModel):
    patient_id: int

class ClaimCreate(ClaimBase):
    pass

class Claim(ClaimBase):
    id: int
    status: str
    created_at: datetime
    class Config:
        orm_mode = True


class EOBBase(BaseModel):
    claim_id: int
    raw_text: str
    extracted_data: str

class EOBCreate(EOBBase):
    pass

class EOB(EOBBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True


class AutomationResultBase(BaseModel):
    claim_id: int
    result_type: str
    details: str

class AutomationResultCreate(AutomationResultBase):
    pass

class AutomationResult(AutomationResultBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True
