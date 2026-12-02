from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from backend.db.database import Base


class ClaimDocument(Base):

    __tablename__ = "claim_documents"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    practice_id = Column(
        Integer,
        ForeignKey("practices.id")
    )

    user_id = Column(
        Integer
    )

    file_name = Column(
        String
    )

    claim_number = Column(
        String
    )

    member_name = Column(
        String
    )

    member_id = Column(
        String
    )

    raw_text = Column(
        Text
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )