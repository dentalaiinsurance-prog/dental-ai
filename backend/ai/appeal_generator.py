def generate_appeal(claim_data, underpayment_data):

    claim_number = claim_data.get(
        "claim_number",
        "UNKNOWN"
    )

    provider = claim_data.get(
        "provider",
        "Dental Provider"
    )

    difference = underpayment_data.get(
        "difference",
        0
    )

    member_name = claim_data.get(
        "member_name",
        "Patient"
    )

    letter = f"""
Subject: Request for Claim Review

Claim Number: {claim_number}
Patient: {member_name}
Provider: {provider}

We respectfully request a review of the above claim.

Our records indicate an allowed amount greater than the
amount reimbursed.

Underpaid Amount: ${difference}

We request reconsideration of the claim and issuance of
any additional benefits due under the patient's policy.

Thank you for your review.

Sincerely,

{provider}
"""

    return letter.strip()