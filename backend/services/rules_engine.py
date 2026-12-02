from schemas.rules import RuleViolation
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData

def run_rules(claim: ClaimIntake, eob: EOBData):
    violations = []

    # Rule 1: Allowed < Charged (underpayment indicator)
    for svc in eob.services:
        if svc.allowed_fee < svc.charged_fee:
            violations.append(
                RuleViolation(
                    rule_id="R001",
                    description=f"Allowed fee for {svc.cdt_code} is lower than charged fee.",
                    severity="medium",
                    recommended_action="Review underpayment and consider appeal."
                )
            )

    # Rule 2: Denial reason exists
    for svc in eob.services:
        if svc.denial_reason:
            violations.append(
                RuleViolation(
                    rule_id="R002",
                    description=f"Service {svc.cdt_code} denied: {svc.denial_reason}",
                    severity="high",
                    recommended_action="Prepare appeal with supporting documentation."
                )
            )

    return violations
