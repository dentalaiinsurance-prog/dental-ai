import re
import json
from backend.carriers.registry import get_carrier_template


def parse_carrier_eob(text: str, carrier: str) -> dict:
    template = get_carrier_template(carrier)

    if not template:
        return {"error": f"No template found for carrier '{carrier}'"}

    extracted = {}

    for key, pattern in template.items():
        matches = re.findall(pattern, text)
        if matches:
            if key == "adjustments":
                extracted[key] = [float(m) for m in matches]
            else:
                extracted[key] = matches[0]

    return extracted
