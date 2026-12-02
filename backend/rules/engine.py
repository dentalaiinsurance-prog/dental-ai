# backend/rules/engine.py
from typing import List, Dict, Any

class RuleResult:
    def __init__(self, code: str, message: str, severity: str = "warning"):
        self.code = code
        self.message = message
        self.severity = severity

    def to_dict(self):
        return {
            "code": self.code,
            "message": self.message,
            "severity": self.severity,
        }

def run_rules_on_claim(claim: Dict[str, Any]) -> List[Dict[str, Any]]:
    results: List[RuleResult] = []

    # Example rule 1: missing tooth number for restorative procedure
    if claim.get("procedure_code", "").startswith("D2") and not claim.get("tooth_number"):
        results.append(
            RuleResult(
                code="MISSING_TOOTH_NUMBER",
                message="Restorative procedure requires a tooth number.",
                severity="error",
            )
        )

    # Example rule 2: non-covered service
    if claim.get("procedure_code") in claim.get("plan_exclusions", []):
        results.append(
            RuleResult(
                code="NON_COVERED_SERVICE",
                message="Procedure is excluded by the patient’s plan.",
                severity="error",
            )
        )

    return [r.to_dict() for r in results]
