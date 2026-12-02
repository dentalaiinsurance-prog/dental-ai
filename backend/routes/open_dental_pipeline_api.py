from fastapi import APIRouter, HTTPException
import os

from backend.integrations.open_dental import (
    OpenDentalClient
)

from backend.ai.claim_parser import (
    parse_claim
)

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

from datetime import datetime

router = APIRouter(
    prefix="/open-dental-pipeline",
    tags=["Open Dental Pipeline"]
)


@router.get("/process-claims")
def process_claims():

    client = OpenDentalClient(
        os.getenv("OPEN_DENTAL_URL"),
        os.getenv("OPEN_DENTAL_API_KEY")
    )

    try:

        claims = client.get_claims()

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Open Dental error: {str(e)}"
        )

    processed_claims = []

    db = SessionLocal()

    try:

        for claim in claims:

            claim_text = str(claim)

            parsed_claim = parse_claim(
                claim_text
            )

            underpayment = detect_underpayment(
                parsed_claim
            )

            appeal = generate_appeal(
                parsed_claim,
                underpayment
            )

            claim_record = ClaimDocument(
                user_id=1,
                file_name="OpenDental",
                claim_number=parsed_claim.get(
                    "claim_number",
                    ""
                ),
                member_name=parsed_claim.get(
                    "member_name",
                    ""
                ),
                member_id=parsed_claim.get(
                    "member_id",
                    ""
                ),
                raw_text=claim_text,
                created_at=datetime.utcnow()
            )

            db.add(claim_record)

            db.commit()

            db.refresh(claim_record)

            processed_claims.append(
                {
                    "claim_id": claim_record.id,
                    "claim": parsed_claim,
                    "underpayment": underpayment,
                    "appeal": appeal
                }
            )

        return {
            "success": True,
            "claims_processed": len(
                processed_claims
            ),
            "results": processed_claims
        }

    finally:

        db.close()