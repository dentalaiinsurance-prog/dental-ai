from fastapi import APIRouter
from sqlalchemy.orm import Session
from backend.db.database import SessionLocal
from backend.db.subscription_model import Subscription

router = APIRouter(
    prefix="/subscriptions",
    tags=["Subscriptions"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_subscriptions():

    db = SessionLocal()

    subscriptions = db.query(Subscription).all()

    return subscriptions
