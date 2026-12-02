import re


def parse_claim(text: str):

    data = {}

    member_name = re.search(
        r"Member Name:\s*(.+)",
        text
    )

    member_id = re.search(
        r"Member ID:\s*(.+)",
        text
    )

    claim_number = re.search(
        r"Claim Number:\s*(.+)",
        text
    )

    provider = re.search(
        r"Provider:\s*(.+)",
        text
    )

    date_of_service = re.search(
        r"Date of Service:\s*(.+)",
        text
    )

    patient_responsibility = re.search(
        r"Patient Responsibility:\s*\$([\d,.]+)",
        text
    )

    total_paid = re.search(
        r"Total Paid Amount:\s*\$([\d,.]+)",
        text
    )

    total_allowed = re.search(
        r"Total Allowed Amount:\s*\$([\d,.]+)",
        text
    )

    if member_name:
        data["member_name"] = member_name.group(1).strip()

    if member_id:
        data["member_id"] = member_id.group(1).strip()

    if claim_number:
        data["claim_number"] = claim_number.group(1).strip()

    if provider:
        data["provider"] = provider.group(1).strip()

    if date_of_service:
        data["date_of_service"] = date_of_service.group(1).strip()

    if patient_responsibility:
        data["patient_responsibility"] = float(
            patient_responsibility.group(1).replace(",", "")
        )

    if total_paid:
        data["total_paid_amount"] = float(
            total_paid.group(1).replace(",", "")
        )

    if total_allowed:
        data["total_allowed_amount"] = float(
            total_allowed.group(1).replace(",", "")
        )

    return data