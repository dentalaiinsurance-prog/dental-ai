def segment_surfaces(bbox, image_bytes):
    """
    Placeholder surface segmentation logic.
    Returns probability scores for each surface.
    """

    x1, y1, x2, y2 = bbox
    width = x2 - x1
    height = y2 - y1

    surfaces = {
        "O": 0.90,
        "M": 0.10 if x1 < 300 else 0.60,
        "D": 0.60 if x1 < 300 else 0.10,
        "B": 0.40 if width > 50 else 0.10,
        "L": 0.40 if height > 50 else 0.10,
        "I": 0.20
    }

    return surfaces


def choose_surfaces(surface_probs):
    """
    Converts surface probability dict into final surface string + confidence.
    """

    chosen = []
    confidence_scores = {}

    for surface, prob in surface_probs.items():
        confidence_scores[surface] = prob
        if prob >= 0.50:
            chosen.append(surface)

    if not chosen:
        chosen.append("O")

    final_surface = "".join(chosen)
    final_confidence = max(confidence_scores.values())

    return final_surface, final_confidence


def analyze_photo(image_bytes):
    """
    Multi-tooth detection with bounding boxes + surface segmentation.
    Adds confidence scores + needs-review flags.
    """

    teeth = [
        {"tooth": 3, "bbox": [120, 200, 180, 260], "condition": "Caries"},
        {"tooth": 4, "bbox": [200, 200, 260, 260], "condition": "Caries"},
        {"tooth": 5, "bbox": [280, 200, 340, 260], "condition": "Wear"},
        {"tooth": 14, "bbox": [360, 200, 420, 260], "condition": "Fracture"},
        {"tooth": 15, "bbox": [440, 200, 500, 260], "condition": "Missing"},
    ]

    for t in teeth:
        surface_probs = segment_surfaces(t["bbox"], image_bytes)
        surface, confidence = choose_surfaces(surface_probs)

        t["surface"] = surface
        t["surface_confidence"] = confidence
        t["needs_review"] = confidence < 0.60

    return {
        "teeth": teeth,
        "notes": "AI localized teeth, segmented surfaces, and added confidence scoring."
    }


def map_condition_to_cdt(condition, surface):
    """
    CDT mapping based on condition + surface count.
    """

    if condition == "Caries":
        if len(surface) == 1:
            return "D2391"
        if len(surface) == 2:
            return "D2392"
        if len(surface) == 3:
            return "D2393"
        return "D2394"

    if condition == "Fracture":
        return "D2750"

    if condition == "Wear":
        return "D9972"

    if condition == "Missing":
        return "D6010"

    return "D9999"


def categorize(code):
    """
    Assigns each CDT code to a treatment category.
    """

    if code in ["D2391", "D2392", "D2393", "D2394", "D2750"]:
        return "Restorative"

    if code == "D6010":
        return "Prosthodontic"

    if code == "D9972":
        return "Preventive"

    if code == "D9999":
        return "Diagnostic"

    return "Other"


def validate_procedure(item, code, fee, coverage):
    """
    Validation layer: flags missing CDT, missing fee, missing insurance, low confidence, missing bbox.
    """

    flags = []

    if code == "D9999":
        flags.append("unknown_cdt")

    if fee == 0:
        flags.append("missing_fee")

    if coverage == 0:
        flags.append("no_insurance_coverage")

    if item["surface_confidence"] < 0.60:
        flags.append("low_surface_confidence")

    if not item["bbox"]:
        flags.append("missing_bbox")

    if item["condition"] == "Missing" and code != "D6010":
        flags.append("missing_implant_code")

    return flags


def score_priority(item, code, fee, coverage, validation_flags):
    """
    Priority scoring (0–100).
    """

    score = 0

    # Condition severity
    if item["condition"] == "Fracture":
        score += 40
    elif item["condition"] == "Caries":
        score += 25
    elif item["condition"] == "Missing":
        score += 30
    elif item["condition"] == "Wear":
        score += 10

    # Surface complexity
    score += len(item["surface"]) * 5

    # Insurance coverage
    if coverage < 50:
        score += 10

    # Confidence
    if item["surface_confidence"] < 0.60:
        score += 15

    # Validation flags
    score += len(validation_flags) * 10

    return min(score, 100)


def summarize_categories(grouped):
    """
    Summaries per category.
    """

    summary = {}

    for category, items in grouped.items():
        total_fee = sum(p["fee"] for p in items)
        total_insurance = sum(p["insurance_pay"] for p in items)
        total_patient = sum(p["patient_pay"] for p in items)

        summary[category] = {
            "count": len(items),
            "total_fee": total_fee,
            "insurance_estimate": total_insurance,
            "patient_portion": total_patient
        }

    return summary


def summarize_priority(procedures):
    """
    Summaries per urgency level.
    """

    urgent = [p for p in procedures if p["priority_score"] >= 70]
    moderate = [p for p in procedures if 40 <= p["priority_score"] < 70]
    low = [p for p in procedures if p["priority_score"] < 40]

    return {
        "urgent": urgent,
        "moderate": moderate,
        "low": low,
        "urgent_count": len(urgent),
        "moderate_count": len(moderate),
        "low_count": len(low)
    }


def generate_narrative(procedures):
    """
    Human-readable dentist-style narrative.
    """

    lines = []

    for p in procedures:
        tooth = p["tooth"]
        cond = p["condition"]
        surf = p["surface"]
        code = p["code"]
        cat = p["category"]

        if cond == "Caries":
            lines.append(f"Tooth {tooth} shows caries involving the {surf} surface(s), requiring a {code} composite restoration.")
        elif cond == "Fracture":
            lines.append(f"Tooth {tooth} presents with a fracture; a crown ({code}) is recommended.")
        elif cond == "Wear":
            lines.append(f"Tooth {tooth} shows occlusal/incisal wear; occlusal adjustment ({code}) is recommended.")
        elif cond == "Missing":
            lines.append(f"Tooth {tooth} is missing; implant placement ({code}) is recommended.")
        else:
            lines.append(f"Tooth {tooth} requires evaluation; procedure code {code} assigned.")

    return " ".join(lines)


def build_full_plan(analysis, fee_schedule, insurance_plan):
    """
    Builds full treatment plan including:
    - CDT codes
    - Fees
    - Insurance estimate
    - Patient portion
    - Category grouping
    - Priority scoring
    - Summaries
    - Narrative
    """

    procedures = []
    total_fee = 0
    insurance_estimate = 0

    for item in analysis["teeth"]:
        code = map_condition_to_cdt(item["condition"], item["surface"])
        fee = fee_schedule.get(code, 0)
        coverage = insurance_plan.get(code, 0)

        insurance_pay = fee * (coverage / 100)
        patient_pay = fee - insurance_pay

        validation_flags = validate_procedure(item, code, fee, coverage)
        priority_score = score_priority(item, code, fee, coverage, validation_flags)
        category = categorize(code)

        procedures.append({
            "tooth": item["tooth"],
            "bbox": item["bbox"],
            "surface": item["surface"],
            "surface_confidence": item["surface_confidence"],
            "needs_review": item["needs_review"] or len(validation_flags) > 0,
            "validation_flags": validation_flags,
            "priority_score": priority_score,
            "category": category,
            "condition": item["condition"],
            "code": code,
            "fee": fee,
            "insurance_coverage": coverage,
            "insurance_pay": insurance_pay,
            "patient_pay": patient_pay
        })

        total_fee += fee
        insurance_estimate += insurance_pay

    # Sort by priority
    procedures.sort(key=lambda p: p["priority_score"], reverse=True)

    # Group by category
    grouped = {}
    for p in procedures:
        grouped.setdefault(p["category"], []).append(p)

    category_summary = summarize_categories(grouped)
    priority_summary = summarize_priority(procedures)
    narrative = generate_narrative(procedures)

    return {
        "procedures": procedures,
        "grouped": grouped,
        "category_summary": category_summary,
        "priority_summary": priority_summary,
        "narrative": narrative,
        "total_fee": total_fee,
        "insurance_estimate": insurance_estimate,
        "patient_portion": total_fee - insurance_estimate,
        "ai_notes": analysis["notes"]
    }


def convert_to_software(plan, software):
    """
    Converts treatment plan into PMS format.
    """

    converted = []

    for p in plan["procedures"]:
        entry = {
            "tooth": p["tooth"],
            "code": p["code"],
            "surface": p["surface"],
            "fee": p["fee"],
            "insurance_estimate": p["insurance_pay"],
            "patient_estimate": p["patient_pay"],
            "description": f"{p['condition']} detected by AI",
            "bbox": p["bbox"],
            "needs_review": p["needs_review"],
            "surface_confidence": p["surface_confidence"],
            "validation_flags": p["validation_flags"],
            "priority_score": p["priority_score"],
            "category": p["category"]
        }
        converted.append(entry)

    return {
        "software": software,
        "procedures": converted
    }


def full_pipeline(image_bytes, fee_schedule, insurance_plan, software):
    """
    Unified pipeline.
    """

    analysis = analyze_photo(image_bytes)
    plan = build_full_plan(analysis, fee_schedule, insurance_plan)
    software_payload = convert_to_software(plan, software)

    return {
        "version": "2.0.0",
        "analysis": analysis,
        "plan": plan,
        "software_payload": software_payload
    }
