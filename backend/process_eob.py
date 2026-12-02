from ocr_engine import extract_text
from eob_parser import parse_eob
from claim_timeline import build_claim_timeline
from underpayment_detector import detect_underpayment


def process_eob(pdf_path: str):
    """
    Full EOB processing pipeline:
    1. OCR the PDF
    2. Parse the extracted text
    3. Build claim timeline
    4. Detect underpayment
    5. Return structured result
    """

    # Step 1: OCR
    raw_text = extract_text(pdf_path)

    # Step 2: Parse EOB text
    parsed = parse_eob(raw_text)

    # Step 3: Build timeline
    timeline = build_claim_timeline(parsed)

    # Step 4: Underpayment detection
    underpayment = detect_underpayment(parsed)

    # Final combined output
    return {
        "raw_text": raw_text,
        "parsed": parsed,
        "timeline": timeline,
        "underpayment": underpayment
    }
