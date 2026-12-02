def check_eligibility(patient, insurance):
    # Simulated eligibility response — replace with real API later
    return {
        "patient": patient.get("name"),
        "insurance": insurance.get("payer_name"),
        "eligible": True,
        "deductible": 50,
        "deductible_remaining": 0,
        "annual_max": 1500,
        "annual_used": 300,
        "annual_remaining": 1200,
        "waiting_periods": {
            "crowns": "None",
            "fillings": "None",
            "major": "6 months"
        },
        "frequency_limits": {
            "cleanings": "2 per year",
            "x-rays": "1 per year"
        },
        "network_status": "In-Network",
        "notes": "Eligibility verified successfully."
    }
