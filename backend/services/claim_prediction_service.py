def predict_claim_outcome(claim, insurance, procedures):
    # Simple rule-based AI placeholder
    denial_risk = 0
    underpayment_risk = 0
    turnaround_days = 14

    # Insurance patterns
    if insurance.lower() in ["metlife", "aetna"]:
        denial_risk += 20
    if insurance.lower() in ["cigna"]:
        underpayment_risk += 25

    # Procedure complexity
    for p in procedures:
        code = p.get("code")
        fee = p.get("fee", 0)

        if code.startswith("D4"):  # crowns
            denial_risk += 10
        if code.startswith("D3"):  # fillings
            underpayment_risk += 10
        if fee > 1000:
            denial_risk += 15

    # Normalize
    denial_risk = min(100, denial_risk)
    underpayment_risk = min(100, underpayment_risk)

    return {
        "denial_risk": denial_risk,
        "underpayment_risk": underpayment_risk,
        "expected_turnaround_days": turnaround_days,
        "ai_summary": f"Claim has a {denial_risk}% denial risk and {underpayment_risk}% underpayment risk."
    }
