from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from backend.db.database import Base


class Practice(Base):

    __tablename__ = "practices"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        nullable=False
    )

    email = Column(
        String,
        unique=True
    )

    phone = Column(
        String
    )

    subscription_status = Column(
        String,
        default="inactive"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )