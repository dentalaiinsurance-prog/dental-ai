import re
from typing import Dict, Any, List

def detect_documentation(claim: Dict[str, Any], clinical: Dict[str, Any]) -> Dict[str, Any]:
    """
    Detects required documentation for a claim based on CDT category and clinical data.
    Returns:
      - present_docs: list of found documentation
      - missing_docs: list of missing documentation
      - flags: list of warnings
    """

    category = claim.get("cdt_category", "Unknown")
    procedure = claim.get("procedure_code", "")
    clinical_notes = clinical.get("notes", "")
    attachments = clinical.get("attachments", [])

    present = []
    missing = []
    flags = []

    # ---------------------------------------------------------
    # X-RAY DETECTION
    # ---------------------------------------------------------

    xrays = {
        "bitewing": any(re.search(r"bitewing", a, re.IGNORECASE) for a in attachments),
        "periapical": any(re.search(r"periapical|pa", a, re.IGNORECASE) for a in attachments),
        "pano": any(re.search(r"pano|panoramic", a, re.IGNORECASE) for a in attachments),
    }

    for xray_type, found in xrays.items():
        if found:
            present.append(f"{xray_type} x-ray")

    # ---------------------------------------------------------
    # PERIO CHART DETECTION
    # ---------------------------------------------------------

    perio_chart_present = any(
        re.search(r"perio chart|periodontal chart|probing", a, re.IGNORECASE)
        for a in attachments
    )

    if perio_chart_present:
        present.append("perio chart")

    # ---------------------------------------------------------
    # CLINICAL NOTES DETECTION
    # ---------------------------------------------------------

    if clinical_notes and len(clinical_notes.strip()) > 10:
        present.append("clinical notes")
    else:
        missing.append("clinical notes")

    # ---------------------------------------------------------
    # NARRATIVE DETECTION
    # ---------------------------------------------------------

    narrative_present = bool(re.search(r"narrative|justification|reason", clinical_notes, re.IGNORECASE))

    if narrative_present:
        present.append("narrative")

    # ---------------------------------------------------------
    # CATEGORY-SPECIFIC REQUIREMENTS
    # ---------------------------------------------------------

    if category == "Restorative":
        if not xrays["periapical"]:
            missing.append("periapical x-ray")
        if not narrative_present:
            missing.append("restorative narrative")

    if category == "Periodontics":
        if not perio_chart_present:
            missing.append("perio chart")
        if not xrays["bitewing"]:
            missing.append("bitewing x-ray")

    if category == "Endodontics":
        if not xrays["periapical"]:
            missing.append("pre-op periapical x-ray")
        if not xrays["periapical"]:
            missing.append("post-op periapical x-ray")
        if not narrative_present:
            missing.append("endodontic narrative")

    if category == "Oral Surgery":
        if not xrays["periapical"] and not xrays["pano"]:
            missing.append("diagnostic x-ray")
        if not narrative_present:
            missing.append("surgical narrative")

    if category == "Orthodontics":
        if not xrays["pano"]:
            missing.append("panoramic x-ray")
        if not narrative_present:
            missing.append("orthodontic justification")

    # ---------------------------------------------------------
    # Flags (warnings)
    # ---------------------------------------------------------

    if "clinical notes" in missing:
        flags.append("Missing clinical notes may cause denial.")

    if category == "Periodontics" and "perio chart" in missing:
        flags.append("Perio chart required for periodontal claims.")

    if category == "Restorative" and "periapical x-ray" in missing:
        flags.append("PA x-ray required for restorative claims.")

    return {
        "present_docs": present,
        "missing_docs": missing,
        "flags": flags,
        "category": category,
        "procedure": procedure
    }
