from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from backend.db.database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(Integer)

    action = Column(String)

    resource = Column(String)

    created_at = Column(DateTime)