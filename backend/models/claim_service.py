from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from backend.db.database import Base


class ClaimService(Base):
    __tablename__ = "claim_services"

    id = Column(Integer, primary_key=True, index=True)

    # FK to Claim table
    claim_id = Column(Integer, ForeignKey("claims.id"), nullable=False)

    code = Column(String, nullable=False)
    fee = Column(Float, nullable=False)
    allowed_amount = Column(Float, nullable=True)
    paid_amount = Column(Float, nullable=True)

    # Relationship back to Claim
    claim = relationship("Claim", back_populates="services")
