from typing import Dict, Any, List
import os
import pickle

import numpy as np
from sklearn.linear_model import LogisticRegression


MODEL_PATH = os.path.join("models", "denial_model.pkl")
os.makedirs("models", exist_ok=True)


# -----------------------------
# Feature extraction
# -----------------------------

def extract_features_for_training(
    claim: Dict[str, Any],
    rules: List[Dict[str, Any]],
    underpayments: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Build a feature dict from claim + rules + underpayments.
    This must match what denial_prediction.py expects.
    """

    rule_error_count = sum(1 for r in rules if r.get("level") == "error")
    rule_warning_count = sum(1 for r in rules if r.get("level") == "warning")

    underpayment_count = sum(1 for u in underpayments if u.get("is_underpaid"))

    denial_reason_count = 1 if claim.get("denial_reason") and claim["denial_reason"].lower() != "none" else 0

    adjustment_count = 0  # placeholder, you can wire real adjustment codes later

    submitted_fee = claim.get("submitted_fee", 100.0)
    paid_amount = claim.get("paid_amount", 0.0)
    benefit_ratio = paid_amount / submitted_fee if submitted_fee > 0 else 0.0

    deductible_met = claim.get("deductible_met", True)

    proc_code = (claim.get("procedure_code") or "").upper()
    is_ortho = proc_code.startswith("D8")  # rough heuristic
    is_perio = proc_code.startswith("D4")  # rough heuristic

    patient_age = claim.get("patient_age", 40)

    return {
        "rule_error_count": rule_error_count,
        "rule_warning_count": rule_warning_count,
        "underpayment_count": underpayment_count,
        "denial_reason_count": denial_reason_count,
        "adjustment_count": adjustment_count,
        "benefit_ratio": benefit_ratio,
        "deductible_met": deductible_met,
        "is_ortho": is_ortho,
        "is_perio": is_perio,
        "patient_age": patient_age,
    }


def features_to_vector(features: Dict[str, Any]) -> np.ndarray:
    """
    Convert feature dict to numeric vector for ML model.
    Order must be consistent.
    """
    return np.array([
        features["rule_error_count"],
        features["rule_warning_count"],
        features["underpayment_count"],
        features["denial_reason_count"],
        features["adjustment_count"],
        features["benefit_ratio"],
        1.0 if features["deductible_met"] else 0.0,
        1.0 if features["is_ortho"] else 0.0,
        1.0 if features["is_perio"] else 0.0,
        features["patient_age"],
    ], dtype=float)


# -----------------------------
# Model loading
# -----------------------------

def load_denial_model():
    if not os.path.exists(MODEL_PATH):
        return None
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


# -----------------------------
# Simple training entry point
# -----------------------------

def train_denial_model(training_data: List[Dict[str, Any]]):
    """
    training_data: list of dicts, each like:
    {
        "claim": {...},
        "rules": [...],
        "underpayments": [...],
        "label": 0 or 1   # 1 = denied, 0 = paid
    }
    """

    X = []
    y = []

    for item in training_data:
        features = extract_features_for_training(
            item["claim"],
            item.get("rules", []),
            item.get("underpayments", [])
        )
        vec = features_to_vector(features)
        X.append(vec)
        y.append(item["label"])

    X = np.array(X, dtype=float)
    y = np.array(y, dtype=int)

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    return model
