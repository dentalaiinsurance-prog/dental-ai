import re
from datetime import datetime
from typing import List, Dict

def extract_eob_data(pdf_path: str) -> dict:
    """
    Phase 3 EOB extractor with table detection.
    Works with Tesseract OCR output.
    """

    text = load_pdf_text(pdf_path)

    # Detect table blocks
    table_blocks = detect_tables(text)

    # Parse line items from tables
    line_items = parse_table_line_items(table_blocks)

    # Fallback: regex extraction if table parsing misses anything
    if not line_items:
        line_items = extract_line_items_regex(text)

    service_date = extract_service_date(text)
    used_benefits = extract_used_benefits(text)
    deductible_met = extract_deductible_met(text)
    adjustments = extract_adjustments(text)
    denial_reasons = extract_denial_reasons(text)

    return {
        "service_date": service_date or datetime.now().date().isoformat(),
        "used_benefits": used_benefits,
        "deductible_met": deductible_met,
        "line_items": line_items,
        "adjustments": adjustments,
        "denial_reasons": denial_reasons,
        "raw_text": text,
        "tables_detected": table_blocks
    }

# ---------------------------------------------------------
# OCR loader (uses your Tesseract OCR output)
# ---------------------------------------------------------

def load_pdf_text(pdf_path: str) -> str:
    from ocr_processor import process_pdf
    return process_pdf(pdf_path)

# ---------------------------------------------------------
# TABLE DETECTION
# ---------------------------------------------------------

def detect_tables(text: str) -> List[str]:
    """
    Detects table-like blocks in OCR text.
    Looks for repeated columns, pipes, spacing patterns, or CDT codes in rows.
    """

    lines = text.splitlines()
    tables = []
    current_table = []

    for line in lines:
        # Heuristic: table rows often contain multiple columns separated by spaces or pipes
        if looks_like_table_row(line):
            current_table.append(line)
        else:
            if current_table:
                tables.append("\n".join(current_table))
                current_table = []

    if current_table:
        tables.append("\n".join(current_table))

    return tables

def looks_like_table_row(line: str) -> bool:
    """
    Heuristics for detecting table rows:
    - Contains CDT code (Dxxxx)
    - Contains multiple numeric columns
    - Contains separators like | or multiple spaces
    """

    if re.search(r"D[0-9]{4}", line):
        return True

    if "|" in line:
        return True

    # Multiple numeric values in one line → likely a row
    if len(re.findall(r"[0-9]+\.[0-9]{2}", line)) >= 2:
        return True

    return False

# ---------------------------------------------------------
# TABLE PARSER
# ---------------------------------------------------------

def parse_table_line_items(table_blocks: List[str]) -> List[Dict]:
    items = []

    for block in table_blocks:
        rows = block.split("\n")

        for row in rows:
            parsed = parse_table_row(row)
            if parsed:
                items.append(parsed)

    return items

def parse_table_row(row: str) -> Dict | None:
    """
    Parses a single table row.
    Handles formats like:
      D1110 | - | 100.00 | 65.00 | 65.00
      D2740   3   1000.00   850.00   800.00
    """

    # Normalize separators
    row = row.replace("|", " ")
    parts = row.split()

    # Must contain CDT code
    code = None
    for p in parts:
        if re.match(r"D[0-9]{4}", p):
            code = p
            break

    if not code:
        return None

    # Extract numeric values
    nums = [float(n) for n in re.findall(r"[0-9]+\.[0-9]{2}", row)]

    if len(nums) < 3:
        return None

    submitted, allowed, paid = nums[:3]

    # Extract tooth number (if present)
    tooth = None
    m = re.search(r"Tooth[:\s]*([0-9\-]+)", row, re.IGNORECASE)
    if m:
        tooth = None if m.group(1) == "-" else m.group(1)

    return {
        "procedure_code": code,
        "tooth_number": tooth,
        "submitted_fee": submitted,
        "allowed_amount": allowed,
        "paid_amount": paid
    }

# ---------------------------------------------------------
# FALLBACK REGEX PARSER
# ---------------------------------------------------------

def extract_line_items_regex(text: str) -> List[Dict]:
    pattern = re.compile(
        r"(D[0-9]{4})"
        r".{0,20}Tooth[:\s]*([0-9\-]+)"
        r".{0,20}Submitted[:\s]*\$?([0-9]+\.[0-9]{2})"
        r".{0,20}Allowed[:\s]*\$?([0-9]+\.[0-9]{2})"
        r".{0,20}Paid[:\s]*\$?([0-9]+\.[0-9]{2})",
        re.IGNORECASE | re.DOTALL
    )

    items = []

    for m in pattern.finditer(text):
        code = m.group(1)
        tooth = m.group(2)
        submitted = float(m.group(3))
        allowed = float(m.group(4))
        paid = float(m.group(5))

        items.append({
            "procedure_code": code,
            "tooth_number": None if tooth == "-" else tooth,
            "submitted_fee": submitted,
            "allowed_amount": allowed,
            "paid_amount": paid
        })

    return items

# ---------------------------------------------------------
# OTHER FIELD EXTRACTORS
# ---------------------------------------------------------

def extract_service_date(text: str) -> str | None:
    patterns = [
        r"Service Date[:\s]*([0-9]{1,2}/[0-9]{1,2}/[0-9]{4})",
        r"Service Date[:\s]*([0-9]{4}-[0-9]{2}-[0-9]{2})",
        r"Date of Service[:\s]*([0-9]{1,2}/[0-9]{1,2}/[0-9]{4})"
    ]
    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m:
            return normalize_date(m.group(1))
    return None

def extract_used_benefits(text: str) -> float:
    m = re.search(r"Used Benefits[:\s]*\$?([0-9]+\.[0-9]{2})", text, re.IGNORECASE)
    return float(m.group(1)) if m else 0.0

def extract_deductible_met(text: str) -> bool:
    m = re.search(r"Deductible[:\s]*(Met|Not Met)", text, re.IGNORECASE)
    if m:
        return m.group(1).lower() == "met"
    return False

# ---------------------------------------------------------
# ADJUSTMENTS & DENIALS
# ---------------------------------------------------------

def extract_adjustments(text: str) -> List[Dict]:
    pattern = re.compile(
        r"(CO|PR|OA|PI)-([0-9]{1,3})[:\s]*(.+?)(?=\n[A-Z]{2}-[0-9]{1,3}|$)",
        re.IGNORECASE | re.DOTALL
    )

    adjustments = []

    for m in pattern.finditer(text):
        group = m.group(1)
        code = m.group(2)
        reason = m.group(3).strip()

        adjustments.append({
            "group": group,
            "code": code,
            "reason": reason
        })

    return adjustments

def extract_denial_reasons(text: str) -> List[str]:
    reasons = []
    pattern = re.compile(r"Denied[:\s]*(.+?)(?=\n|$)", re.IGNORECASE)
    for m in pattern.finditer(text):
        reasons.append(m.group(1).strip())
    return reasons

# ---------------------------------------------------------
# HELPERS
# ---------------------------------------------------------

def normalize_date(date_str: str) -> str:
    try:
        if "/" in date_str:
            m, d, y = date_str.split("/")
            return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"
        return date_str
    except:
        return date_str
