def generate_appeal_letter(claim_json, issues):
    patient = claim_json.get("patient_name", "the patient")
    claim_number = claim_json.get("claim_number", "N/A")
    insurance = claim_json.get("insurance_name", "the insurance carrier")

    letter = []
    letter.append("Dental Claim Appeal Letter")
    letter.append("--------------------------------")
    letter.append(f"Claim Number: {claim_number}")
    letter.append(f"Patient: {patient}")
    letter.append("")
    letter.append(f"To Whom It May Concern at {insurance},")
    letter.append("")
    letter.append("We are submitting an appeal regarding the processing of the above claim. "
                  "After reviewing the Explanation of Benefits (EOB), we identified the following issues:")
    letter.append("")

    for issue in issues:
        letter.append(f"- {issue['code']}: {issue['type']} — {issue['message']}")

    letter.append("")
    letter.append("We respectfully request a review and correction of these items. "
                  "Please provide updated allowed amounts, corrected payments, or clarification "
                  "regarding any denied procedures.")
    letter.append("")
    letter.append("Thank you for your prompt attention to this matter.")
    letter.append("")
    letter.append("Sincerely,")
    letter.append("The Dental Office Billing Department")

    return "\n".join(letter)
