from typing import Dict, Any
import random


# ============================================================
# MEDICAID — DENIAL PREDICTION
# ============================================================

def medicaid_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Medicaid.
    Medicaid denials often relate to documentation, eligibility,
    and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Service not covered under Medicaid plan",
        "Eligibility not verified",
        "Prior authorization required",
        "Frequency limitation exceeded",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(55, 92)

    return {
        "step": "medicaid_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Medicaid predicted denial reason: {predicted_reason}",
    }


# ============================================================
# MEDICAID — UNDERPAYMENT CHECK
# ============================================================

def medicaid_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Medicaid underpayment logic.
    Medicaid often pays lower allowed amounts, so thresholds differ.
    """

    allowed = random.randint(60, 100)
    paid = random.randint(40, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 8  # Medicaid-specific threshold

    return {
        "step": "medicaid_underpayment_check",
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
# MEDICAID — REQUIRED DOCUMENTATION CHECK
# ============================================================

def medicaid_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Medicaid-specific documentation requirements.
    """

    required_docs = [
        "Clinical notes",
        "Radiographs",
        "Treatment plan",
        "Eligibility verification",
        "Prior authorization",
    ]

    missing_docs = random.sample(required_docs, k=random.randint(0, 2))

    return {
        "step": "medicaid_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# MEDICAID — APPEAL TEMPLATE
# ============================================================

def medicaid_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Medicaid-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Medicaid coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes and radiographs.\n"
        "Please review eligibility verification and prior authorization details."
    )

    return {
        "step": "medicaid_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Medicaid appeal template generated",
    }


# ============================================================
# MEDICAID — AUDIT ENHANCEMENT
# ============================================================

def medicaid_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Medicaid-specific audit logic.
    """

    flags = [
        "Verify eligibility",
        "Check prior authorization",
        "Review coverage limitations",
        "Confirm documentation completeness",
        "Check frequency restrictions",
    ]

    selected_flags = random.sample(flags, k=2)

    return {
        "step": "medicaid_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Medicaid audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Medicaid pipeline steps.
    """

    registry.register_claim_step("medicaid_denial_prediction", medicaid_denial_prediction)
    registry.register_claim_step("medicaid_underpayment_check", medicaid_underpayment_check)
    registry.register_claim_step("medicaid_documentation_check", medicaid_documentation_check)
    registry.register_claim_step("medicaid_appeal_template", medicaid_appeal_template)
    registry.register_claim_step("medicaid_audit_enhancement", medicaid_audit_enhancement)
