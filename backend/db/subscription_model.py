from sqlalchemy import Column, Integer, String, DateTime
from backend.db.database import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=False)

    stripe_customer_id = Column(String, unique=True)

    stripe_subscription_id = Column(String, unique=True)

    plan_name = Column(String, default="Professional")

    status = Column(String, default="inactive")

    current_period_end = Column(DateTime)

    created_at = Column(DateTime)

    updated_at = Column(DateTime)