def parse_era_835(text):
    lines = text.split("\n")
    results = []

    current_proc = {}

    for line in lines:
        parts = line.split("*")

        # CLP segment = claim payment info
        if parts[0] == "CLP":
            current_proc = {
                "claim_number": parts[1],
                "status": parts[2],
                "total_charge": float(parts[3]),
                "payment": float(parts[4]),
                "patient_responsibility": float(parts[5]),
                "procedures": []
            }

        # SVC segment = procedure payment info
        if parts[0] == "SVC":
            code = parts[1].replace("AD:", "").replace("HC:", "")
            allowed = float(parts[2])
            paid = float(parts[3])

            current_proc["procedures"].append({
                "code": code,
                "allowed": allowed,
                "paid": paid
            })

        # End of claim block
        if parts[0] == "PLB":
            results.append(current_proc)
            current_proc = {}

    return results
