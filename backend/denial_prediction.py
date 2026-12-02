from typing import List, Dict, Any
import math

from ml_training import (
    extract_features_for_training,
    features_to_vector,
    load_denial_model
)

def predict_denial(
    claim: Dict[str, Any],
    rules: List[Dict[str, Any]],
    underpayments: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    ML-enabled denial prediction.
    - If a trained model exists (models/denial_model.pkl), use it.
    - Otherwise, fall back to a logistic-style scoring system.
    """

    # Extract features (same structure used for training)
    features = extract_features_for_training(claim, rules, underpayments)

    # Try loading trained ML model
    model = load_denial_model()

    if model is not None:
        # ML prediction path
        vec = features_to_vector(features)
        prob = float(model.predict_proba([vec])[0][1])  # probability of denial
        score = prob
        model_used = True
    else:
        # Fallback scoring path
        score = logistic_score(features)
        model_used = False

    level = risk_level(score)
    reasons = build_reasons(features)

    return {
        "risk_score": int(round(score * 100)),
        "risk_level": level,
        "reasons": reasons,
        "features": features,
        "model_used": model_used
    }

# ---------------------------------------------------------
# Fallback logistic-style scoring (used when no ML model)
# ---------------------------------------------------------

def logistic_score(features: Dict[str, Any]) -> float:
    x = 0.0

    # Rule engine signals
    x += 0.8 * features["rule_error_count"]
    x += 0.4 * features["rule_warning_count"]

    # Underpayments
    x += 0.5 * features["underpayment_count"]

    # EOB denial reasons
    x += 1.0 * features["denial_reason_count"]

    # Adjustment codes (CO-45, PR-1, etc.)
    x += 0.3 * features["adjustment_count"]

    # Financial ratios
    if features["benefit_ratio"] < 0.5:
        x += 0.7
    elif features["benefit_ratio"] < 0.8:
        x += 0.3

    # Deductible
    if not features["deductible_met"]:
        x += 0.4

    # Category-specific risk
    if features["is_ortho"]:
        x += 0.6
    if features["is_perio"]:
        x += 0.4

    # Age nuance
    age = features["patient_age"]
    if age < 10 or age > 75:
        x += 0.2

    # Base bias
    b = -1.0

    return sigmoid(x + b)

def sigmoid(z: float) -> float:
    try:
        return 1.0 / (1.0 + math.exp(-z))
    except OverflowError:
        return 0.0 if z < 0 else 1.0

# ---------------------------------------------------------
# Risk level mapping
# ---------------------------------------------------------

def risk_level(score: float) -> str:
    if score >= 0.7:
        return "HIGH"
    elif score >= 0.4:
        return "MEDIUM"
    else:
        return "LOW"

# ---------------------------------------------------------
# Human-readable reasons
# ---------------------------------------------------------

def build_reasons(features: Dict[str, Any]) -> List[str]:
    reasons: List[str] = []

    if features["rule_error_count"] > 0:
        reasons.append(f"{features['rule_error_count']} rule error(s) detected")

    if features["rule_warning_count"] > 0:
        reasons.append(f"{features['rule_warning_count']} rule warning(s) detected")

    if features["underpayment_count"] > 0:
        reasons.append(f"{features['underpayment_count']} underpayment issue(s) found")

    if features["denial_reason_count"] > 0:
        reasons.append(f"{features['denial_reason_count']} denial reason(s) present in EOB")

    if features["adjustment_count"] > 0:
        reasons.append(f"{features['adjustment_count']} adjustment code(s) applied")

    if features["benefit_ratio"] < 0.5:
        reasons.append("Paid amount is less than 50% of submitted fee")
    elif features["benefit_ratio"] < 0.8:
        reasons.append("Paid amount is between 50% and 80% of submitted fee")

    if not features["deductible_met"]:
        reasons.append("Deductible not met")

    if features["is_ortho"]:
        reasons.append("Orthodontic procedure (often stricter plan rules)")
    if features["is_perio"]:
        reasons.append("Periodontal procedure (documentation frequently required)")

    age = features["patient_age"]
    if age < 10:
        reasons.append("Very young patient (may trigger extra review)")
    elif age > 75:
        reasons.append("Older patient (may trigger extra review)")

    if not reasons:
        reasons.append("No strong denial predictors detected")

    return reasons
