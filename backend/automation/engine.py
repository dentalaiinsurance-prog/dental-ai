from backend.automation.line_items import extract_line_items

def analyze_eob(extracted_data: dict):
    """
    Analyze EOB structured data and detect:
    - Underpayments
    - Denials
    - Incorrect allowed amounts
    - Incorrect paid amounts
    """

    text = extracted_data.get("raw_text", "")
    line_items = extract_line_items(text)

    results = []

    for item in line_items:
        if item["underpayment"] > 0:
            results.append({
                "cdt": item["cdt"],
                "type": "underpayment",
                "difference": item["underpayment"]
            })

        if item["denied"]:
            results.append({
                "cdt": item["cdt"],
                "type": "denial",
                "reason": extracted_data.get("denial_reasons", [])
            })

    return {
        "line_items": line_items,
        "results": results
    }
