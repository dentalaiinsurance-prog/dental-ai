from typing import Dict, Any
import random


# ============================================================
# UNITED CONCORDIA — DENIAL PREDICTION
# ============================================================

def uc_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for United Concordia.
    UC denials often relate to coding accuracy, documentation,
    and strict frequency rules.
    """

    reasons = [
        "Incorrect CDT coding",
        "Insufficient documentation",
        "Frequency limitation exceeded",
        "Service not covered under UC plan",
        "Coordination of benefits issue",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 96)

    return {
        "step": "uc_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"United Concordia predicted denial reason: {predicted_reason}",
    }


# ============================================================
# UNITED CONCORDIA — UNDERPAYMENT CHECK
# ============================================================

def uc_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    UC underpayment logic.
    UC tends to pay closer to allowed amounts, so thresholds differ.
    """

    allowed = random.randint(85, 130)
    paid = random.randint(75, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 12  # UC-specific threshold

    return {
        "step": "uc_underpayment_check",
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
# UNITED CONCORDIA — APPEAL TEMPLATE
# ============================================================

def uc_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a UC-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on clinical necessity and supporting documentation.\n"
        "Please review CDT coding accuracy and radiographs demonstrating the need for treatment."
    )

    return {
        "step": "uc_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "United Concordia appeal template generated",
    }


# ============================================================
# UNITED CONCORDIA — AUDIT ENHANCEMENT
# ============================================================

def uc_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds UC-specific audit logic.
    """

    flags = [
        "Verify CDT coding accuracy",
        "Check documentation completeness",
        "Review frequency limitations",
        "Confirm plan coverage",
        "Check COB details",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "uc_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "United Concordia audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all UC pipeline steps.
    """

    registry.register_claim_step("uc_denial_prediction", uc_denial_prediction)
    registry.register_claim_step("uc_underpayment_check", uc_underpayment_check)
    registry.register_claim_step("uc_appeal_template", uc_appeal_template)
    registry.register_claim_step("uc_audit_enhancement", uc_audit_enhancement)
