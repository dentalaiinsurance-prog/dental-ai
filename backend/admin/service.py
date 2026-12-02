from sqlalchemy.orm import Session
from backend.db import models


def get_all_clinics(db: Session):
    return db.query(models.Clinic).all()


def get_all_users(db: Session):
    return db.query(models.User).all()


def get_all_subscriptions(db: Session):
    return db.query(models.Subscription).all()


def get_all_claims(db: Session):
    return db.query(models.Claim).all()
