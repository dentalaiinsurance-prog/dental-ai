import re


def parse_eob(text: str) -> dict:
    """
    Basic EOB parser that extracts common fields.
    Expand this as needed.
    """

    cleaned = text.replace("\n", " ").replace("\r", " ")

    def find(pattern):
        match = re.search(pattern, cleaned, re.IGNORECASE)
        return match.group(1).strip() if match else None

    return {
        "claim_id": find(r"Claim\s*ID[:\s]+([A-Za-z0-9\-]+)"),
        "patient": find(r"Patient[:\s]+([A-Za-z\s]+)"),
        "provider": find(r"Provider[:\s]+([A-Za-z\s]+)"),
        "total_charge": find(r"Total\s*Charge[:\s]+\$?([0-9\.,]+)"),
        "allowed_amount": find(r"Allowed\s*Amount[:\s]+\$?([0-9\.,]+)"),
        "paid_amount": find(r"Paid\s*Amount[:\s]+\$?([0-9\.,]+)")
    }
