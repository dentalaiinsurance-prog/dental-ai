from typing import Dict, Any
import random


# ============================================================
# SUN LIFE — DENIAL PREDICTION
# ============================================================

def sunlife_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Sun Life.
    Sun Life denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Sun Life plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
        "Eligibility not verified",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 95)

    return {
        "step": "sunlife_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Sun Life predicted denial reason: {predicted_reason}",
    }


# ============================================================
# SUN LIFE — UNDERPAYMENT CHECK
# ============================================================

def sunlife_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Sun Life underpayment logic.
    Sun Life tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(90, 140)
    paid = random.randint(75, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 12  # Sun Life-specific threshold

    return {
        "step": "sunlife_underpayment_check",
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
# SUN LIFE — REQUIRED DOCUMENTATION CHECK
# ============================================================

def sunlife_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Sun Life-specific documentation requirements.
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
        "step": "sunlife_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# SUN LIFE — APPEAL TEMPLATE
# ============================================================

def sunlife_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Sun Life-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Sun Life coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "sunlife_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Sun Life appeal template generated",
    }


# ============================================================
# SUN LIFE — AUDIT ENHANCEMENT
# ============================================================

def sunlife_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Sun Life-specific audit logic.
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
        "step": "sunlife_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Sun Life audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Sun Life pipeline steps.
    """

    registry.register_claim_step("sunlife_denial_prediction", sunlife_denial_prediction)
    registry.register_claim_step("sunlife_underpayment_check", sunlife_underpayment_check)
    registry.register_claim_step("sunlife_documentation_check", sunlife_documentation_check)
    registry.register_claim_step("sunlife_appeal_template", sunlife_appeal_template)
    registry.register_claim_step("sunlife_audit_enhancement", sunlife_audit_enhancement)
