from pydantic import BaseModel
from typing import Optional
from datetime import date


class ClaimServiceCreate(BaseModel):
    procedure_code: str
    description: Optional[str] = None
    tooth: Optional[str] = None
    surface: Optional[str] = None
    fee: float
    allowed_amount: Optional[float] = None
    paid_amount: Optional[float] = None
    date_of_service: Optional[date] = None


class ClaimServiceUpdate(BaseModel):
    procedure_code: Optional[str] = None
    description: Optional[str] = None
    tooth: Optional[str] = None
    surface: Optional[str] = None
    fee: Optional[float] = None
    allowed_amount: Optional[float] = None
    paid_amount: Optional[float] = None
    date_of_service: Optional[date] = None
