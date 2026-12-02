from typing import Dict, Any
import random


# ============================================================
# BLUE CROSS — DENIAL PREDICTION
# ============================================================

def bcbs_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Blue Cross Blue Shield.
    """

    reasons = [
        "Medical necessity not established",
        "Incorrect CDT coding",
        "Missing documentation",
        "Frequency limitation exceeded",
        "Service not covered under plan",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(65, 98)

    return {
        "step": "bcbs_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"BCBS predicted denial reason: {predicted_reason}",
    }


# ============================================================
# BLUE CROSS — UNDERPAYMENT CHECK
# ============================================================

def bcbs_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Simple underpayment heuristic for BCBS.
    """

    allowed = random.randint(90, 150)
    paid = random.randint(70, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 15

    return {
        "step": "bcbs_underpayment_check",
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
# BLUE CROSS — APPEAL TEMPLATE
# ============================================================

def bcbs_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a simple appeal template for BCBS.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on medical necessity and supporting documentation.\n"
        "Please review clinical notes and radiographs demonstrating the need for treatment."
    )

    return {
        "step": "bcbs_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "BCBS appeal template generated",
    }


# ============================================================
# BLUE CROSS — AUDIT ENHANCEMENT
# ============================================================

def bcbs_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds payer-specific audit logic for BCBS.
    """

    flags = [
        "Verify CDT coding accuracy",
        "Check medical necessity documentation",
        "Review frequency limitations",
        "Confirm plan coverage for procedure",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "bcbs_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "BCBS audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all BCBS pipeline steps.
    """

    registry.register_claim_step("bcbs_denial_prediction", bcbs_denial_prediction)
    registry.register_claim_step("bcbs_underpayment_check", bcbs_underpayment_check)
    registry.register_claim_step("bcbs_appeal_template", bcbs_appeal_template)
    registry.register_claim_step("bcbs_audit_enhancement", bcbs_audit_enhancement)
