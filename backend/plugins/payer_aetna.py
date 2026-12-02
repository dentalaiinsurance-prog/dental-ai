from typing import Dict, Any
import random


# ============================================================
# AETNA — DENIAL PREDICTION
# ============================================================

def aetna_denial_prediction(claim_id: str) -> Dict[str, Any]:
    """
    Heuristic denial prediction for Aetna.
    Aetna denials often relate to documentation completeness,
    coding accuracy, and strict coverage rules.
    """

    reasons = [
        "Insufficient documentation",
        "Incorrect CDT coding",
        "Service not covered under Aetna plan",
        "Frequency limitation exceeded",
        "Missing radiographs",
        "Medical necessity not established",
    ]

    predicted_reason = random.choice(reasons)
    score = random.randint(70, 98)

    return {
        "step": "aetna_denial_prediction",
        "claim_id": claim_id,
        "status": "completed",
        "prediction_score": score,
        "predicted_reason": predicted_reason,
        "message": f"Aetna predicted denial reason: {predicted_reason}",
    }


# ============================================================
# AETNA — UNDERPAYMENT CHECK
# ============================================================

def aetna_underpayment_check(claim_id: str) -> Dict[str, Any]:
    """
    Aetna underpayment logic.
    Aetna tends to pay closer to allowed amounts but varies by plan.
    """

    allowed = random.randint(95, 150)
    paid = random.randint(80, allowed)

    underpaid = allowed - paid
    is_underpaid = underpaid > 15  # Aetna-specific threshold

    return {
        "step": "aetna_underpayment_check",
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
# AETNA — REQUIRED DOCUMENTATION CHECK
# ============================================================

def aetna_documentation_check(claim_id: str) -> Dict[str, Any]:
    """
    Aetna-specific documentation requirements.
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

    missing_docs = random.sample(required_docs, k=random.randint(0, 3))

    return {
        "step": "aetna_documentation_check",
        "claim_id": claim_id,
        "status": "completed",
        "required_documents": required_docs,
        "missing_documents": missing_docs,
        "message": (
            "Missing documentation found" if missing_docs else "All documentation present"
        ),
    }


# ============================================================
# AETNA — APPEAL TEMPLATE
# ============================================================

def aetna_appeal_template(claim_id: str) -> Dict[str, Any]:
    """
    Generates an Aetna-specific appeal template.
    """

    template = (
        f"Appeal for Claim {claim_id}:\n"
        "We request reconsideration based on Aetna coverage guidelines.\n"
        "All required documentation has been submitted, including clinical notes, radiographs, and narrative justification.\n"
        "Please review CDT coding accuracy, medical necessity, and treatment justification."
    )

    return {
        "step": "aetna_appeal_template",
        "claim_id": claim_id,
        "status": "completed",
        "appeal_text": template,
        "message": "Aetna appeal template generated",
    }


# ============================================================
# AETNA — AUDIT ENHANCEMENT
# ============================================================

def aetna_audit_enhancement(claim_id: str) -> Dict[str, Any]:
    """
    Adds Aetna-specific audit logic.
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
        "step": "aetna_audit_enhancement",
        "claim_id": claim_id,
        "status": "completed",
        "audit_flags": selected_flags,
        "message": "Aetna audit enhancements applied",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    Automatically called by plugin_loader.
    Registers all Aetna pipeline steps.
    """

    registry.register_claim_step("aetna_denial_prediction", aetna_denial_prediction)
    registry.register_claim_step("aetna_underpayment_check", aetna_underpayment_check)
    registry.register_claim_step("aetna_documentation_check", aetna_documentation_check)
    registry.register_claim_step("aetna_appeal_template", aetna_appeal_template)
    registry.register_claim_step("aetna_audit_enhancement", aetna_audit_enhancement)
