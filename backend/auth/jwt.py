from datetime import datetime, timedelta

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.models import User

# ============================
# JWT CONFIG
# ============================

SECRET_KEY = "your-access-secret-key"
REFRESH_SECRET_KEY = "your-refresh-secret-key"
ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# ============================
# TOKEN CREATION
# ============================

def create_access_token(
    data: dict,
    expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES
):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=expires_minutes
    )

    to_encode.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def create_refresh_token(
    data: dict,
    expires_days: int = REFRESH_TOKEN_EXPIRE_DAYS
):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        days=expires_days
    )

    to_encode.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
        to_encode,
        REFRESH_SECRET_KEY,
        algorithm=ALGORITHM
    )


# ============================
# TOKEN DECODING
# ============================

def decode_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token"
        )


def decode_refresh_token(token: str):
    try:
        payload = jwt.decode(
            token,
            REFRESH_SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired refresh token"
        )


# ============================
# CURRENT USER EXTRACTION
# ============================

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    payload = decode_access_token(token)

    email = payload.get("sub")

    if email is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )

    user = (
        db.query(User)
        .filter(User.username == email)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# ============================
# ROLE CHECKING (RBAC)
# ============================

def require_role(required_role: str):

    def role_checker(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
    ):
        user = get_current_user(token, db)

        if hasattr(user, "role"):
            if user.role != required_role:
                raise HTTPException(
                    status_code=403,
                    detail="Forbidden: insufficient role"
                )

        return user

    return role_checker