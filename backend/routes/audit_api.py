from fastapi import APIRouter
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.db.audit_log_model import AuditLog

router = APIRouter(
    prefix="/audit",
    tags=["Audit Logs"]
)


@router.get("/")
def get_audit_logs():

    db = SessionLocal()

    try:

        logs = (
            db.query(AuditLog)
            .order_by(
                AuditLog.created_at.desc()
            )
            .all()
        )

        return logs

    finally:

        db.close()