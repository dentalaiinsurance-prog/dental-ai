from datetime import datetime

from backend.ocr_processor import process_pdf

from backend.ai.claim_parser import parse_claim

from backend.ai.underpayment_detector import (
    detect_underpayment
)

from backend.ai.appeal_generator import (
    generate_appeal
)

from backend.db.database import SessionLocal
from backend.db.claim_document_model import (
    ClaimDocument
)


def process_claim(
    pdf_path: str,
    user_id: int,
    file_name: str
):

    # OCR

    raw_text = process_pdf(pdf_path)

    # Parse

    claim_data = parse_claim(raw_text)

    # Underpayment

    underpayment = detect_underpayment(
        claim_data
    )

    # Appeal

    appeal = generate_appeal(
        claim_data,
        underpayment
    )

    # Save Claim

    db = SessionLocal()

    try:

        claim_record = ClaimDocument(
            user_id=user_id,
            file_name=file_name,
            claim_number=claim_data.get(
                "claim_number",
                ""
            ),
            member_name=claim_data.get(
                "member_name",
                ""
            ),
            member_id=claim_data.get(
                "member_id",
                ""
            ),
            raw_text=raw_text,
            created_at=datetime.utcnow()
        )

        db.add(claim_record)

        db.commit()

        db.refresh(claim_record)

    finally:

        db.close()

    return {

        "claim_id": claim_record.id,

        "claim_data": claim_data,

        "underpayment": underpayment,

        "appeal": appeal,

        "raw_text": raw_text
    }