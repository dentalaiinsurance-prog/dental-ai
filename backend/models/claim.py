from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from backend.db.database import Base


class Claim(Base):
    __tablename__ = "claims"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    claim_id = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )

    patient_name = Column(
        String,
        nullable=False
    )

    carrier_id = Column(
        String,
        nullable=False
    )

    clinic_id = Column(
        Integer,
        ForeignKey("clinics.id"),
        nullable=False
    )

    services = relationship(
        "ClaimService",
        back_populates="claim",
        cascade="all, delete-orphan"
    )