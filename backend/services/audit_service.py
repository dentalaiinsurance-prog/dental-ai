from datetime import datetime

from backend.db.database import SessionLocal

from backend.db.audit_log_model import (
    AuditLog
)


def write_audit_log(
    user_id,
    action,
    resource
):

    db = SessionLocal()

    try:

        log = AuditLog(
            user_id=user_id,
            action=action,
            resource=resource,
            created_at=datetime.utcnow()
        )

        db.add(log)

        db.commit()

    finally:

        db.close()
