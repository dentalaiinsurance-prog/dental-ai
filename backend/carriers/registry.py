from backend.carriers.templates import CARRIER_TEMPLATES

def get_carrier_template(carrier_name: str):
    carrier_name = carrier_name.lower().replace(" ", "_")
    return CARRIER_TEMPLATES.get(carrier_name)
