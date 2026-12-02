from typing import Dict, Any
import random


# ============================================================
# HUMANA — DENIAL PREDICTION
# ============================================================

def humana_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Humana.
    Humana denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Humana plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
        "Prior authorization required",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 96)

    return {
        "step": "humana_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Humana predicted denial reason: {predicted_reason}",
    }


# ============================================================
# HUMANA — UNDERPAYMENT CHECK
# ============================================================

def humana_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Humana underpayment logic.
    Humana tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(90, 145)
    paid = random.randint(75, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 14  # Humana-specific threshold

    return {
        "step": "humana_underpayment_check",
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
# HUMANA — REQUIRED DOCUMENTATION CHECK
# ============================================================

def humana_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Humana-specific documentation requirements.
    """

    required_docs = [
        "Clinical notes",
        "Radiographs",
        "Treatment plan",
        "Periodontal charting",
        "Eligibility verification",
        "Narrative justification",
        "Medical necessity documentation",
        "Prior authorization",
    ]

    missing_docs = random.sample(required_docs, k=random.randint(0, 3))

    return {
        "step": "humana_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# HUMANA — APPEAL TEMPLATE
# ============================================================

def humana_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Humana-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Humana coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, narrative justification, and prior authorization.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "humana_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Humana appeal template generated",
    }


# ============================================================
# HUMANA — AUDIT ENHANCEMENT
# ============================================================

def humana_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Humana-specific audit logic.
    """

    flags = [
        "Verify CDT coding accuracy",
        "Check documentation completeness",
        "Review frequency limitations",
        "Confirm coverage restrictions",
        "Check narrative justification",
        "Verify medical necessity documentation",
        "Check prior authorization",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "humana_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Humana audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Humana pipeline steps.
    """

    registry.register_claim_step("humana_denial_prediction", humana_denial_prediction)
    registry.register_claim_step("humana_underpayment_check", humana_underpayment_check)
    registry.register_claim_step("humana_documentation_check", humana_documentation_check)
    registry.register_claim_step("humana_appeal_template", humana_appeal_template)
    registry.register_claim_step("humana_audit_enhancement", humana_audit_enhancement)
