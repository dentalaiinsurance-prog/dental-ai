from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.auth.jwt import get_current_user

from backend.admin.schemas import (
    AdminClinic,
    AdminUser,
    AdminSubscription,
    AdminClaim
)

from backend.admin.service import (
    get_all_clinics,
    get_all_users,
    get_all_subscriptions,
    get_all_claims
)

router = APIRouter(prefix="/admin", tags=["Admin"])


# ============================
# ADMIN CHECK
# ============================
def require_admin(user):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")


# ============================
# LIST ALL CLINICS
# ============================
@router.get("/clinics", response_model=list[AdminClinic])
def admin_clinics(user=Depends(get_current_user), db: Session = Depends(get_db)):
    require_admin(user)
    return get_all_clinics(db)


# ============================
# LIST ALL USERS
# ============================
@router.get("/users", response_model=list[AdminUser])
def admin_users(user=Depends(get_current_user), db: Session = Depends(get_db)):
    require_admin(user)
    return get_all_users(db)


# ============================
# LIST ALL SUBSCRIPTIONS
# ============================
@router.get("/subscriptions", response_model=list[AdminSubscription])
def admin_subscriptions(user=Depends(get_current_user), db: Session = Depends(get_db)):
    require_admin(user)
    return get_all_subscriptions(db)


# ============================
# LIST ALL CLAIMS
# ============================
@router.get("/claims", response_model=list[AdminClaim])
def admin_claims(user=Depends(get_current_user), db: Session = Depends(get_db)):
    require_admin(user)
    return get_all_claims(db)
