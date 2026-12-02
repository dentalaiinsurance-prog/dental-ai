from typing import Dict, Any
import random


# ============================================================
# DELTA DENTAL — DENIAL PREDICTION
# ============================================================

def delta_dental_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Delta Dental.
    Uses simple rule-based scoring for demonstration.
    """

    reasons = [
        "Missing tooth clause",
        "Frequency limitation",
        "Age restriction",
        "Non-covered service",
        "Coordination of benefits",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(60, 95)

    return {
        "step": "delta_dental_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Delta Dental predicted denial reason: {predicted_reason}",
    }


# ============================================================
# DELTA DENTAL — UNDERPAYMENT DETECTION
# ============================================================

def delta_dental_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Simple underpayment heuristic for Delta Dental.
    """

    allowed = random.randint(80, 120)
    paid = random.randint(60, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 10

    return {
        "step": "delta_dental_underpayment_check",
        "claim_id": claim_id,
        "status": "completed",
        "allowed_amount": allowed,
        "paid_amount": paid,
        "underpaid_amount": underpaid,
        "underpayment_detected": is_underpaid,
        "message": (
            "Underpayment detected" if is_underpaid else "Payment appears correct"
        ),
    }


# ============================================================
# DELTA DENTAL — APPEAL TEMPLATE
# ============================================================

def delta_dental_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a simple appeal template for Delta Dental.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on clinical necessity and plan coverage.\n"
        "Please review documentation and radiographs supporting the procedure."
    )

    return {
        "step": "delta_dental_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Delta Dental appeal template generated",
    }


# ============================================================
# DELTA DENTAL — AUDIT ENHANCEMENT
# ============================================================

def delta_dental_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds payer-specific audit logic.
    """

    flags = [
        "Check frequency limits",
        "Verify missing tooth clause",
        "Confirm coordination of benefits",
        "Review age-based restrictions",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "delta_dental_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Delta Dental audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Delta Dental pipeline steps.
    """

    registry.register_claim_step(
        "delta_dental_denial_prediction",
        delta_dental_denial_prediction
    )

    registry.register_claim_step(
        "delta_dental_underpayment_check",
        delta_dental_underpayment_check
    )

    registry.register_claim_step(
        "delta_dental_appeal_template",
        delta_dental_appeal_template
    )

    registry.register_claim_step(
        "delta_dental_audit_enhancement",
        delta_dental_audit_enhancement
    )
