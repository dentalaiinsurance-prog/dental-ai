def export_to_all_pms(plan):
    """
    Convert unified treatment plan into PMS-specific payloads.
    All PMS formats share the same structure for MVP.
    """

    procedures = plan["plan"]["procedures"]

    def build_payload(format_name):
        return {
            "format": format_name,
            "procedures": [
                {
                    "tooth": p["tooth"],
                    "code": p["code"],
                    "surface": p["surface"],
                    "fee": p["fee"],
                    "description": p["condition"],
                    "category": p["category"]
                }
                for p in procedures
            ]
        }

    return {
        "OpenDental": build_payload("OpenDental"),
        "Dentrix": build_payload("Dentrix"),
        "Eaglesoft": build_payload("Eaglesoft"),
        "Curve": build_payload("Curve"),
        "tab32": build_payload("tab32"),
        "Oryx": build_payload("Oryx"),
        "CareStack": build_payload("CareStack"),
        "Ascend": build_payload("Ascend"),
        "Universal": build_payload("Universal")
    }
