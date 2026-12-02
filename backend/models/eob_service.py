from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class EOBService(Base):
    __tablename__ = "eob_services"

    id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(String, ForeignKey("eobs.claim_id"))
    cdt_code = Column(String)
    charged_fee = Column(Float)
    allowed_fee = Column(Float)
    paid_amount = Column(Float)
    denial_reason = Column(String, nullable=True)

    eob = relationship("EOB", back_populates="services")
