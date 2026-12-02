from typing import Dict, Any
import random


# ============================================================
# CUSTOM CLAIM STEP
# ============================================================

def custom_claim_check(claim_id: str) -> Dict[str, Any]:
    """
    Example custom claim step.
    Pretends to run a payer-specific validation.
    """

    score = random.randint(70, 100)

    return {
        "step": "custom_claim_check",
        "claim_id": claim_id,
        "status": "completed",
        "validation_score": score,
        "message": f"Custom claim validation score: {score}",
    }


# ============================================================
# CUSTOM PATIENT STEP
# ============================================================

def custom_patient_enhancement(patient_id: str) -> Dict[str, Any]:
    """
    Example custom patient step.
    Pretends to run an AI-based patient engagement enhancement.
    """

    engagement_level = random.choice(["low", "medium", "high"])

    return {
        "step": "custom_patient_enhancement",
        "patient_id": patient_id,
        "status": "completed",
        "engagement_level": engagement_level,
        "message": f"AI engagement level: {engagement_level}",
    }


# ============================================================
# REGISTER FUNCTION (REQUIRED)
# ============================================================

def register(registry):
    """
    This function is automatically called by plugin_loader.
    It registers new claim and patient pipeline steps.
    """

    registry.register_claim_step("custom_claim_check", custom_claim_check)
    registry.register_patient_step("custom_patient_enhancement", custom_patient_enhancement)
