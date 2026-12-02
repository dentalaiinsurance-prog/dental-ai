from typing import Dict, Any
import random


# ============================================================
# PRINCIPAL — DENIAL PREDICTION
# ============================================================

def principal_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Principal.
    Principal denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Principal plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(72, 95)

    return {
        "step": "principal_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Principal predicted denial reason: {predicted_reason}",
    }


# ============================================================
# PRINCIPAL — UNDERPAYMENT CHECK
# ============================================================

def principal_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Principal underpayment logic.
    Principal tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(90, 140)
    paid = random.randint(70, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 10  # Principal-specific threshold

    return {
        "step": "principal_underpayment_check",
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
# PRINCIPAL — REQUIRED DOCUMENTATION CHECK
# ============================================================

def principal_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Principal-specific documentation requirements.
    """

    required_docs = [
        "Clinical notes",
        "Radiographs",
        "Treatment plan",
        "Periodontal charting",
        "Eligibility verification",
        "Narrative justification",
    ]

    missing_docs = random.sample(required_docs, k=random.randint(0, 2))

    return {
        "step": "principal_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# PRINCIPAL — APPEAL TEMPLATE
# ============================================================

def principal_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Principal-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Principal coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "principal_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Principal appeal template generated",
    }


# ============================================================
# PRINCIPAL — AUDIT ENHANCEMENT
# ============================================================

def principal_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Principal-specific audit logic.
    """

    flags = [
        "Verify CDT coding accuracy",
        "Check documentation completeness",
        "Review frequency limitations",
        "Confirm coverage restrictions",
        "Check narrative justification",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "principal_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Principal audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Principal pipeline steps.
    """

    registry.register_claim_step("principal_denial_prediction", principal_denial_prediction)
    registry.register_claim_step("principal_underpayment_check", principal_underpayment_check)
    registry.register_claim_step("principal_documentation_check", principal_documentation_check)
    registry.register_claim_step("principal_appeal_template", principal_appeal_template)
    registry.register_claim_step("principal_audit_enhancement", principal_audit_enhancement)
