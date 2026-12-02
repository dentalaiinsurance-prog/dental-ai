CDT_CATEGORIES = {
    "D1110": "Preventive",
    "D1120": "Preventive",
    "D1208": "Preventive",
    "D2740": "Restorative",
    "D2750": "Restorative",
    "D2950": "Restorative",
    "D2940": "Restorative",
    "D4341": "Periodontics",
    "D4342": "Periodontics",
    "D6240": "Prosthodontics",
    "D6750": "Prosthodontics",
    "D8080": "Orthodontics",
    "D8090": "Orthodontics"
}

def get_cdt_category(code: str) -> str:
    return CDT_CATEGORIES.get(code, "Unknown")

def enrich_claim_with_category(claim: dict) -> dict:
    code = claim.get("procedure_code")
    claim["cdt_category"] = get_cdt_category(code)
    return claim
