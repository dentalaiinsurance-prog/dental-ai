def get_payer_profile(payer: str) -> dict:
    payer = payer.lower()
    profiles = {
        "delta": {
            "name": "Delta Dental",
            "denial_bias": "moderate",
            "doc_strictness": "high"
        },
        "aetna": {
            "name": "Aetna",
            "denial_bias": "high",
            "doc_strictness": "medium"
        },
        "metlife": {
            "name": "MetLife",
            "denial_bias": "low",
            "doc_strictness": "medium"
        },
        "cigna": {
            "name": "Cigna",
            "denial_bias": "medium",
            "doc_strictness": "high"
        }
    }
    return profiles.get(payer, {"name": payer, "denial_bias": "unknown", "doc_strictness": "unknown"})

def adjust_denial_risk_for_payer(denial: dict, payer: str) -> dict:
    profile = get_payer_profile(payer)
    bias = profile.get("denial_bias")

    score = denial.get("risk_score", 0)

    if bias == "high":
        score = min(100, score + 10)
    elif bias == "low":
        score = max(0, score - 10)

    denial["risk_score"] = score
    denial["payer_profile"] = profile
    return denial
