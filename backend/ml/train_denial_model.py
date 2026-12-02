import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

from backend.db.database import SessionLocal
from backend.models import Claim


def load_claim_data():
    db = SessionLocal()

    rows = []
    claims = db.query(Claim).all()

    for c in claims:
        services = c.services

        total_fee = sum(s.fee or 0 for s in services)
        total_allowed = sum(s.allowed_amount or 0 for s in services)
        total_paid = sum(s.paid_amount or 0 for s in services)

        denied = 1 if total_paid < total_allowed else 0

        rows.append({
            "total_fee": total_fee,
            "total_allowed": total_allowed,
            "total_paid": total_paid,
            "carrier_id": str(c.carrier_id or "").lower(),
            "denied": denied
        })

    db.close()
    return pd.DataFrame(rows)


def train_model():
    df = load_claim_data()

    df["carrier_id_encoded"] = df["carrier_id"].astype("category").cat.codes

    X = df[["total_fee", "total_allowed", "total_paid", "carrier_id_encoded"]]
    y = df["denied"]

    model = RandomForestClassifier(n_estimators=200)
    model.fit(X, y)

    with open("denial_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Model trained and saved as denial_model.pkl")


if __name__ == "__main__":
    train_model()
