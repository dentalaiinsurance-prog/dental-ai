from fastapi import Depends, HTTPException
from backend.auth.jwt import SECRET_KEY, ALGORITHM
from jose import jwt

def require_role(required_role: str):
    def role_checker(token: str = Depends(...)):
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        role = payload.get("role")
        if role != required_role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return payload
    return role_checker
