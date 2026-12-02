from sqlalchemy import Column, Integer, String
from backend.db.database import Base

class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    address = Column(String)

    phone = Column(String)

    email = Column(String)