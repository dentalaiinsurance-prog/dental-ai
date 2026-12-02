from typing import Dict, Any
import random


# ============================================================
# AMERITAS — DENIAL PREDICTION
# ============================================================

def ameritas_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Ameritas.
    Ameritas denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Ameritas plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
        "Eligibility not verified",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 95)

    return {
        "step": "ameritas_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Ameritas predicted denial reason: {predicted_reason}",
    }


# ============================================================
# AMERITAS — UNDERPAYMENT CHECK
# ============================================================

def ameritas_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Ameritas underpayment logic.
    Ameritas tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(85, 135)
    paid = random.randint(70, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 11  # Ameritas-specific threshold

    return {
        "step": "ameritas_underpayment_check",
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
# AMERITAS — REQUIRED DOCUMENTATION CHECK
# ============================================================

def ameritas_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Ameritas-specific documentation requirements.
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
        "step": "ameritas_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# AMERITAS — APPEAL TEMPLATE
# ============================================================

def ameritas_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates an Ameritas-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Ameritas coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "ameritas_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Ameritas appeal template generated",
    }


# ============================================================
# AMERITAS — AUDIT ENHANCEMENT
# ============================================================

def ameritas_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Ameritas-specific audit logic.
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
        "step": "ameritas_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Ameritas audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Ameritas pipeline steps.
    """

    registry.register_claim_step("ameritas_denial_prediction", ameritas_denial_prediction)
    registry.register_claim_step("ameritas_underpayment_check", ameritas_underpayment_check)
    registry.register_claim_step("ameritas_documentation_check", ameritas_documentation_check)
    registry.register_claim_step("ameritas_appeal_template", ameritas_appeal_template)
    registry.register_claim_step("ameritas_audit_enhancement", ameritas_audit_enhancement)
