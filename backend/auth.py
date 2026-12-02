import json
import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter()

# -----------------------------
# JWT CONFIG
# -----------------------------
SECRET_KEY = "supersecretkey123"   # replace with env var in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# -----------------------------
# PASSWORD HASHING
# -----------------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# -----------------------------
# LOAD USERS
# -----------------------------
USERS_FILE = "users.json"

def load_users():
    if not os.path.exists(USERS_FILE):
        raise Exception("users.json not found")
    with open(USERS_FILE, "r") as f:
        return json.load(f)

# -----------------------------
# REQUEST MODEL
# -----------------------------
class LoginRequest(BaseModel):
    username: str
    password: str

# -----------------------------
# CREATE JWT TOKEN
# -----------------------------
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# -----------------------------
# LOGIN ENDPOINT
# -----------------------------
@router.post("/auth/login")
def login(req: LoginRequest):
    users = load_users()

    if req.username not in users:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    user = users[req.username]

    if not pwd_context.verify(req.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token({
        "sub": req.username,
        "role": user["role"]
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "role": user["role"]
    }
