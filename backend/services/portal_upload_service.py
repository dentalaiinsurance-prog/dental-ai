def upload_to_portal(claim_number, insurance, pdf_bytes):
    # Simulated upload — replace with real API later
    return {
        "claim_number": claim_number,
        "insurance": insurance,
        "status": "uploaded",
        "message": f"Packet uploaded to {insurance} portal successfully."
    }
