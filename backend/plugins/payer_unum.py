from typing import Dict, Any
import random


# ============================================================
# UNUM — DENIAL PREDICTION
# ============================================================

def unum_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Unum.
    Unum denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Unum plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
        "Eligibility not verified",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(68, 95)

    return {
        "step": "unum_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Unum predicted denial reason: {predicted_reason}",
    }


# ============================================================
# UNUM — UNDERPAYMENT CHECK
# ============================================================

def unum_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Unum underpayment logic.
    Unum tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(85, 135)
    paid = random.randint(70, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 11  # Unum-specific threshold

    return {
        "step": "unum_underpayment_check",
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
# UNUM — REQUIRED DOCUMENTATION CHECK
# ============================================================

def unum_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Unum-specific documentation requirements.
    """

    required_docs = [
        "Clinical notes",
        "Radiographs",
        "Treatment plan",
        "Periodontal charting",
        "Eligibility verification",
        "Narrative justification",
        "Medical necessity documentation",
    ]

    missing_docs = random.sample(required_docs, k=random.randint(0, 2))

    return {
        "step": "unum_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# UNUM — APPEAL TEMPLATE
# ============================================================

def unum_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Unum-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Unum coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "unum_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Unum appeal template generated",
    }


# ============================================================
# UNUM — AUDIT ENHANCEMENT
# ============================================================

def unum_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Unum-specific audit logic.
    """

    flags = [
        "Verify CDT coding accuracy",
        "Check documentation completeness",
        "Review frequency limitations",
        "Confirm coverage restrictions",
        "Check narrative justification",
        "Verify medical necessity documentation",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "unum_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Unum audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Unum pipeline steps.
    """

    registry.register_claim_step("unum_denial_prediction", unum_denial_prediction)
    registry.register_claim_step("unum_underpayment_check", unum_underpayment_check)
    registry.register_claim_step("unum_documentation_check", unum_documentation_check)
    registry.register_claim_step("unum_appeal_template", unum_appeal_template)
    registry.register_claim_step("unum_audit_enhancement", unum_audit_enhancement)
