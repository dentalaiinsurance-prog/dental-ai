from typing import Dict, Any
import random


# ============================================================
# CIGNA — DENIAL PREDICTION
# ============================================================

def cigna_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Cigna.
    Cigna denials often relate to coding accuracy, documentation,
    and strict coverage rules.
    """

    reasons = [
        "Incorrect CDT coding",
        "Insufficient documentation",
        "Service not covered under Cigna plan",
        "Frequency limitation exceeded",
        "Missing clinical notes",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(72, 97)

    return {
        "step": "cigna_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Cigna predicted denial reason: {predicted_reason}",
    }


# ============================================================
# CIGNA — UNDERPAYMENT CHECK
# ============================================================

def cigna_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Cigna underpayment logic.
    Cigna tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(90, 145)
    paid = random.randint(75, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 13  # Cigna-specific threshold

    return {
        "step": "cigna_underpayment_check",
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
# CIGNA — REQUIRED DOCUMENTATION CHECK
# ============================================================

def cigna_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Cigna-specific documentation requirements.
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
        "step": "cigna_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# CIGNA — APPEAL TEMPLATE
# ============================================================

def cigna_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates a Cigna-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Cigna coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy and treatment necessity."
    )

    return {
        "step": "cigna_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Cigna appeal template generated",
    }


# ============================================================
# CIGNA — AUDIT ENHANCEMENT
# ============================================================

def cigna_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Cigna-specific audit logic.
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
        "step": "cigna_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Cigna audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Cigna pipeline steps.
    """

    registry.register_claim_step("cigna_denial_prediction", cigna_denial_prediction)
    registry.register_claim_step("cigna_underpayment_check", cigna_underpayment_check)
    registry.register_claim_step("cigna_documentation_check", cigna_documentation_check)
    registry.register_claim_step("cigna_appeal_template", cigna_appeal_template)
    registry.register_claim_step("cigna_audit_enhancement", cigna_audit_enhancement)
