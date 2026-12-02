# Carrier-specific regex templates for EOB parsing

CARRIER_TEMPLATES = {
    "delta_dental": {
        "patient_name": r"Patient[:\s]+([A-Za-z\s]+)",
        "member_id": r"Member\s*ID[:\s]+(\S+)",
        "claim_number": r"Claim\s*Number[:\s]+(\S+)",
        "total_charge": r"Total\s*Charge[:\s]+\$?([\d\.]+)",
        "allowed_amount": r"Allowed\s*Amount[:\s]+\$?([\d\.]+)",
        "paid_amount": r"Paid\s*Amount[:\s]+\$?([\d\.]+)",
        "adjustments": r"Adjustment[:\s]+\$?([\d\.]+)"
    },

    "metlife": {
        "patient_name": r"Patient\s*Name[:\s]+([A-Za-z\s]+)",
        "member_id": r"Subscriber\s*ID[:\s]+(\S+)",
        "claim_number": r"Reference\s*Number[:\s]+(\S+)",
        "total_charge": r"Submitted\s*Charge[:\s]+\$?([\d\.]+)",
        "allowed_amount": r"Plan\s*Allowance[:\s]+\$?([\d\.]+)",
        "paid_amount": r"Benefit\s*Paid[:\s]+\$?([\d\.]+)",
        "adjustments": r"Adj\s*Code[:\s]+\$?([\d\.]+)"
    },

    "aetna": {
        "patient_name": r"Patient[:\s]+([A-Za-z\s]+)",
        "member_id": r"Member\s*Number[:\s]+(\S+)",
        "claim_number": r"Claim\s*ID[:\s]+(\S+)",
        "total_charge": r"Charge[:\s]+\$?([\d\.]+)",
        "allowed_amount": r"Allowed[:\s]+\$?([\d\.]+)",
        "paid_amount": r"Paid[:\s]+\$?([\d\.]+)",
        "adjustments": r"Adj\s*Amt[:\s]+\$?([\d\.]+)"
    }
}
