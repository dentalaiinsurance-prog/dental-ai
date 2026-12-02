from pydantic import BaseModel, EmailStr
from datetime import datetime


# ============================
# USER BASE
# ============================
class UserBase(BaseModel):
    email: EmailStr


# ============================
# USER REGISTER
# ============================
class UserRegister(UserBase):
    password: str


# ============================
# USER LOGIN
# ============================
class UserLogin(UserBase):
    password: str


# ============================
# USER RESPONSE
# ============================
class UserResponse(UserBase):
    id: int
    role: str
    is_verified: bool
    active_clinic_id: int | None
    created_at: datetime

    class Config:
        orm_mode = True


# ============================
# TOKEN RESPONSE
# ============================
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# ============================
# EMAIL VERIFICATION
# ============================
class EmailVerification(BaseModel):
    token: str


# ============================
# PASSWORD RESET REQUEST
# ============================
class PasswordResetRequest(BaseModel):
    email: EmailStr


# ============================
# PASSWORD RESET SUBMIT
# ============================
class PasswordResetSubmit(BaseModel):
    token: str
    new_password: str


# ============================
# CLINIC CREATE
# ============================
class ClinicCreate(BaseModel):
    name: str


# ============================
# CLINIC RESPONSE
# ============================
class ClinicResponse(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True


# ============================
# INVITE CREATE
# ============================
class InviteCreate(BaseModel):
    email: EmailStr
    role: str = "staff"


# ============================
# INVITE ACCEPT
# ============================
class InviteAccept(BaseModel):
    token: str
