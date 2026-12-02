from backend.db.database import SessionLocal

from backend.db.claim_document_model import (
    ClaimDocument
)


def get_dashboard_metrics():

    db = SessionLocal()

    try:

        claims = db.query(
            ClaimDocument
        ).all()

        claims_processed = len(claims)

        underpayments_found = 0

        appeals_generated = 0

        potential_revenue_recovery = 0.0

        for claim in claims:

            raw_text = (
                claim.raw_text or ""
            ).lower()

            if "underpayment" in raw_text:

                underpayments_found += 1

            if "appeal" in raw_text:

                appeals_generated += 1

        return {

            "claims_processed":
                claims_processed,

            "underpayments_found":
                underpayments_found,

            "appeals_generated":
                appeals_generated,

            "potential_revenue_recovery":
                round(
                    potential_revenue_recovery,
                    2
                )
        }

    finally:

        db.close()