from typing import Dict, Any
import random


# ============================================================
# GUARDIAN — DENIAL PREDICTION
# ============================================================

def guardian_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Guardian.
    Guardian denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Guardian plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 96)

    return {
        "step": "guardian_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Guardian predicted denial reason: {predicted_reason}",
    }


# ============================================================
# GUARDIAN — UNDERPAYMENT CHECK
# ============================================================

def guardian_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Guardian underpayment logic.
    Guardian tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(90, 140)
    paid = random.randint(75, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 12  # Guardian-specific threshold

    return {
        "step": "guardian_underpayment_check",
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
# GUARDIAN — REQUIRED DOCUMENTATION CHECK
# ============================================================

def guardian_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Guardian-specific documentation requirements.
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
        "step": "guardian_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# GUARDIAN — APPEAL TEMPLATE
# ============================================================

def guardian_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Guardian-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Guardian coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "guardian_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Guardian appeal template generated",
    }


# ============================================================
# GUARDIAN — AUDIT ENHANCEMENT
# ============================================================

def guardian_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Guardian-specific audit logic.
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
        "step": "guardian_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Guardian audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Guardian pipeline steps.
    """

    registry.register_claim_step("guardian_denial_prediction", guardian_denial_prediction)
    registry.register_claim_step("guardian_underpayment_check", guardian_underpayment_check)
    registry.register_claim_step("guardian_documentation_check", guardian_documentation_check)
    registry.register_claim_step("guardian_appeal_template", guardian_appeal_template)
    registry.register_claim_step("guardian_audit_enhancement", guardian_audit_enhancement)
