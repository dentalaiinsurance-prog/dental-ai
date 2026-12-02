from schemas.carrier_ai import CarrierAnalysis
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData

def analyze_carrier_behavior(claim: ClaimIntake, eob: EOBData = None):
    # Simple carrier-specific logic (expand later)
    carrier = claim.carrier_id.lower()

    # Default values
    risk_score = 0.5
    predicted_outcome = "unknown"
    notes = ""

    # Example carrier-specific behavior
    if "delta" in carrier:
        risk_score = 0.7
        predicted_outcome = "likely denial"
        notes = "Delta Dental tends to deny frequency-based procedures."

    elif "metlife" in carrier:
        risk_score = 0.4
        predicted_outcome = "likely partial payment"
        notes = "MetLife often reduces fees based on UCR schedules."

    elif "aetna" in carrier:
        risk_score = 0.6
        predicted_outcome = "likely underpayment"
        notes = "Aetna frequently applies CO-45 adjustments."

    else:
        risk_score = 0.5
        predicted_outcome = "unknown"
        notes = "No carrier-specific data available."

    return CarrierAnalysis(
        carrier_id=claim.carrier_id,
        claim_id=claim.claim_id,
        risk_score=risk_score,
        predicted_outcome=predicted_outcome,
        notes=notes
    )
