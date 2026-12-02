import re

# ============================
# HELPER FUNCTIONS
# ============================

def extract_cdt_codes(text: str):
    """
    Extract CDT codes like D0120, D1110, D2740, etc.
    """
    return re.findall(r"D\d{4}", text)


def extract_amounts(text: str):
    """
    Extract dollar amounts like 123.45 or 45.00
    """
    amounts = re.findall(r"\$?\s?(\d+\.\d{2})", text)
    return [float(a) for a in amounts]


def extract_adjustments(text: str):
    """
    Extract adjustments (negative amounts)
    """
    adjustments = re.findall(r"-\s?(\d+\.\d{2})", text)
    return [float(a) for a in adjustments]


def extract_denial_reasons(text: str):
    """
    Basic denial reason detection
    """
    reasons = []

    patterns = {
        "not_covered": r"not\s+covered|non-covered",
        "missing_info": r"missing\s+information",
        "no_preauth": r"no\s+pre[- ]?authorization",
        "frequency_limit": r"frequency\s+limit",
        "age_limit": r"age\s+limit",
        "plan_exclusion": r"plan\s+exclusion",
    }

    for reason, pattern in patterns.items():
        if re.search(pattern, text, re.IGNORECASE):
            reasons.append(reason)

    return reasons


# ============================
# CARRIER-SPECIFIC LOGIC
# ============================

def parse_delta_dental(text: str):
    return {
        "carrier": "delta_dental",
        "cdt_codes": extract_cdt_codes(text),
        "amounts": extract_amounts(text),
        "adjustments": extract_adjustments(text),
        "denial_reasons": extract_denial_reasons(text),
    }


def parse_metlife(text: str):
    return {
        "carrier": "metlife",
        "cdt_codes": extract_cdt_codes(text),
        "amounts": extract_amounts(text),
        "adjustments": extract_adjustments(text),
        "denial_reasons": extract_denial_reasons(text),
    }


def parse_aetna(text: str):
    return {
        "carrier": "aetna",
        "cdt_codes": extract_cdt_codes(text),
        "amounts": extract_amounts(text),
        "adjustments": extract_adjustments(text),
        "denial_reasons": extract_denial_reasons(text),
    }


def parse_default(text: str):
    return {
        "carrier": "unknown",
        "cdt_codes": extract_cdt_codes(text),
        "amounts": extract_amounts(text),
        "adjustments": extract_adjustments(text),
        "denial_reasons": extract_denial_reasons(text),
    }


# ============================
# MAIN PARSER ENTRY POINT
# ============================

def parse_eob_data(text: str, carrier: str):
    carrier = carrier.lower()

    if carrier == "delta_dental":
        return parse_delta_dental(text)

    if carrier == "metlife":
        return parse_metlife(text)

    if carrier == "aetna":
        return parse_aetna(text)

    # fallback
    return parse_default(text)
