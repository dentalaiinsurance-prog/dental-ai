from typing import Dict, List

# ============================================================
# AUTOMATION PACK DEFINITIONS
# ============================================================

AUTOMATION_PACKS: Dict[str, Dict] = {
    "denial_defense": {
        "name": "Denial Defense Pack",
        "description": "AI-powered denial prediction, documentation checks, and appeal automation.",
        "price": "$29/mo",
        "plugins": [
            "delta_dental",
            "blue_cross",
            "cigna",
            "aetna",
            "guardian",
            "principal",
            "humana",
            "unum",
            "sunlife",
            "ameritas",
        ]
    },

    "revenue_recovery": {
        "name": "Revenue Recovery Pack",
        "description": "Underpayment detection and audit intelligence for all major payers.",
        "price": "$39/mo",
        "plugins": [
            "delta_dental",
            "blue_cross",
            "medicaid",
            "united_concordia",
            "metlife",
            "cigna",
            "aetna",
            "guardian",
            "principal",
            "humana",
            "ameritas",
        ]
    },

    "medicaid_compliance": {
        "name": "Medicaid Compliance Pack",
        "description": "Documentation, eligibility, and prior authorization automation for Medicaid.",
        "price": "$19/mo",
        "plugins": [
            "medicaid"
        ]
    },

    "ppo_optimization": {
        "name": "PPO Optimization Pack",
        "description": "Denial prediction, underpayment checks, and appeal automation for PPO plans.",
        "price": "$49/mo",
        "plugins": [
            "delta_dental",
            "blue_cross",
            "united_concordia",
            "metlife",
            "cigna",
            "aetna",
            "guardian",
            "principal",
            "humana",
            "ameritas",
        ]
    }
}
