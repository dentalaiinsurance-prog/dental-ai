import re

CARRIER_PATTERNS = {
    "delta_dental": [
        r"Delta\s*Dental",
        r"DELTA\s*DENTAL",
        r"DDP"
    ],
    "metlife": [
        r"MetLife",
        r"METLIFE",
        r"Met Life"
    ],
    "aetna": [
        r"Aetna",
        r"AETNA"
    ],
    "cigna": [
        r"Cigna",
        r"CIGNA"
    ],
    "bcbs": [
        r"Blue\s*Cross",
        r"Blue\s*Shield",
        r"BCBS"
    ],
    "guardian": [
        r"Guardian",
        r"GUARDIAN"
    ],
    "humana": [
        r"Humana",
        r"HUMANA"
    ],
    "principal": [
        r"Principal",
        r"PRINCIPAL"
    ],
    "geha": [
        r"GEHA"
    ],
    "united_concordia": [
        r"United\s*Concordia",
        r"UCCI"
    ]
}


def detect_carrier(text: str) -> str:
    text_upper = text.upper()

    for carrier, patterns in CARRIER_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text_upper):
                return carrier

    return "unknown"
