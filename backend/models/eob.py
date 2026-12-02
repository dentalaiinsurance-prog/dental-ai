from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from backend.db.database import Base

import datetime


class EOB(Base):
    __tablename__ = "eobs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    claim_id = Column(
        String,
        ForeignKey("claims.claim_id"),
        nullable=False
    )

    extracted_text = Column(Text)

    processed = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime,
        default=datetime.datetime.utcnow
    )

    claim = relationship(
        "Claim",
        back_populates="eobs"
    )