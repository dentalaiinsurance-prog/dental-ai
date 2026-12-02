import re

def extract_line_items(text: str):
    """
    Extract line items from EOB text.
    Each line item typically contains:
    - CDT code (Dxxxx)
    - Charge amount
    - Allowed amount
    - Paid amount
    - Adjustments
    """

    # Find CDT codes
    codes = re.findall(r"(D\d{4})", text)

    # Find amounts
    amounts = re.findall(r"\$?\s?(\d+\.\d{2})", text)
    amounts = [float(a) for a in amounts]

    # Basic grouping assumption:
    # For each CDT code, take 3 amounts:
    # charge, allowed, paid
    line_items = []

    idx = 0
    for code in codes:
        if idx + 2 < len(amounts):
            charge = amounts[idx]
            allowed = amounts[idx + 1]
            paid = amounts[idx + 2]

            line_items.append({
                "cdt": code,
                "charge": charge,
                "allowed": allowed,
                "paid": paid,
                "underpayment": charge - paid if paid < charge else 0,
                "denied": paid == 0,
            })

            idx += 3

    return line_items
