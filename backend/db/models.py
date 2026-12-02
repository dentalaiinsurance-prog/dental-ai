from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    ForeignKey,
    DateTime,
    Text
)

from sqlalchemy.orm import relationship

from datetime import datetime

from .database import Base


# ============================
# DSO
# ============================

class DSO(Base):
    __tablename__ = "dsos"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, index=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    clinics = relationship(
        "Clinic",
        back_populates="dso"
    )

    users = relationship(
        "User",
        back_populates="dso"
    )


# ============================
# Users
# ============================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(
        String,
        unique=True,
        index=True
    )

    password_hash = Column(String)

    # Roles:
    # admin
    # owner
    # billing
    # dentist
    # frontdesk
    # auditor

    role = Column(
        String,
        default="frontdesk"
    )

    is_verified = Column(
        Boolean,
        default=False
    )

    verification_code = Column(
        String,
        nullable=True
    )

    dso_id = Column(
        Integer,
        ForeignKey("dsos.id"),
        nullable=True
    )

    clinic_id = Column(
        Integer,
        ForeignKey("clinics.id"),
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    dso = relationship(
        "DSO",
        back_populates="users"
    )

    clinic = relationship(
        "Clinic",
        back_populates="users"
    )


# ============================
# Clinics
# ============================

class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        index=True
    )

    dso_id = Column(
        Integer,
        ForeignKey("dsos.id")
    )

    # Stripe Billing

    stripe_customer_id = Column(
        String,
        nullable=True
    )

    stripe_subscription_id = Column(
        String,
        nullable=True
    )

    subscription_status = Column(
        String,
        default="inactive"
    )

    subscription_plan = Column(
        String,
        default="starter"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    dso = relationship(
        "DSO",
        back_populates="clinics"
    )

    users = relationship(
        "User",
        back_populates="clinic"
    )

    claims = relationship(
        "ClinicClaim",
        back_populates="clinic"
    )

    coverages = relationship(
        "Coverage",
        back_populates="clinic"
    )


# ============================
# Claims
# ============================

class ClinicClaim(Base):
    __tablename__ = "clinic_claims"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    patient_name = Column(String)

    amount = Column(Float)

    status = Column(
        String,
        default="Pending"
    )

    doctor = Column(
        String,
        nullable=True
    )

    cdt_code = Column(
        String,
        nullable=True
    )

    clinic_id = Column(
        Integer,
        ForeignKey("clinics.id")
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    clinic = relationship(
        "Clinic",
        back_populates="claims"
    )

    eobs = relationship(
        "EOB",
        back_populates="claim"
    )

    insurance_id = Column(
        Integer,
        ForeignKey("insurances.id"),
        nullable=True
    )

    insurance = relationship(
        "Insurance",
        back_populates="claims"
    )


# ============================
# EOBs
# ============================

class EOB(Base):
    __tablename__ = "eobs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    claim_id = Column(
        Integer,
        ForeignKey("clinic_claims.id")
    )

    file_path = Column(String)

    raw_text = Column(Text)

    allowed = Column(Float)

    paid = Column(Float)

    patient_resp = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    claim = relationship(
        "ClinicClaim",
        back_populates="eobs"
    )


# ============================
# Insurance
# ============================

class Insurance(Base):
    __tablename__ = "insurances"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    plan_name = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    claims = relationship(
        "ClinicClaim",
        back_populates="insurance"
    )

    coverages = relationship(
        "Coverage",
        back_populates="insurance"
    )


# ============================
# Coverage Rules
# ============================

class Coverage(Base):
    __tablename__ = "coverages"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    clinic_id = Column(
        Integer,
        ForeignKey("clinics.id")
    )

    insurance_id = Column(
        Integer,
        ForeignKey("insurances.id")
    )

    cdt_code = Column(
        String,
        index=True
    )

    category = Column(String)

    coverage_percent = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    clinic = relationship(
        "Clinic",
        back_populates="coverages"
    )

    insurance = relationship(
        "Insurance",
        back_populates="coverages"
    )