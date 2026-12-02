from sqlalchemy.orm import Session
from db import SessionLocal

from models.claim import Claim
from models.eob import EOB
from models.claim_service import ClaimService
from models.eob_service import EOBService

from services.rules_engine import run_rules
from services.underpayment_engine import check_underpayment
from services.appeals_engine import generate_appeal_letter
from services.timeline_engine import build_timeline
from services.carrier_ai_engine import analyze_carrier_behavior

from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData


def run_full_automation(claim_id: str):
    db: Session = SessionLocal()

    # 1. Load claim from DB
    claim = db.query(Claim).filter(Claim.claim_id == claim_id).first()
    if not claim:
        db.close()
        return {"status": "error", "message": "Claim not found"}

    # 2. Load EOB from DB
    eob = db.query(EOB).filter(EOB.claim_id == claim_id).first()

    # ⭐ 7. Load service lines from DB
    claim_services = db.query(ClaimService).filter(ClaimService.claim_id == claim_id).all()
    eob_services = db.query(EOBService).filter(EOBService.claim_id == claim_id).all()

    # Convert DB → Pydantic
    claim_schema = ClaimIntake(
        claim_id=claim.claim_id,
        patient_id=claim.patient_id,
        provider_id=claim.provider_id,
        carrier_id=claim.carrier_id,
        date_of_service=str(claim.date_of_service),
        services=[{"cdt_code": s.cdt_code, "fee": s.fee} for s in claim_services],
        notes=None
    )

    eob_schema = None
    if eob:
        eob_schema = EOBData(
            claim_id=eob.claim_id,
            carrier_id=eob.carrier_id,
            total_charged=eob.total_charged,
            total_allowed=eob.total_allowed,
            total_paid=eob.total_paid,
            adjustments=eob.adjustments,
            services=[
                {
                    "cdt_code": s.cdt_code,
                    "charged_fee": s.charged_fee,
                    "allowed_fee": s.allowed_fee,
                    "paid_amount": s.paid_amount,
                    "denial_reason": s.denial_reason
                }
                for s in eob_services
            ]
        )

    # 3. Run rules engine
    rule_violations = run_rules(claim_schema, eob_schema) if eob_schema else []

    # 4. Underpayment detection
    underpayment = check_underpayment(eob_schema) if eob_schema else None

    # 5. Appeal generation
    appeal = None
    if eob_schema and (rule_violations or (underpayment and underpayment.total_underpaid > 0)):
        appeal = generate_appeal_letter(claim_schema, eob_schema, underpayment)

    # 6. Carrier AI analysis
    carrier_analysis = analyze_carrier_behavior(claim_schema, eob_schema)

    # 7. Timeline
    timeline = build_timeline(
        claim=claim_schema,
        eob=eob_schema,
        rule_violations=rule_violations,
        underpayment=underpayment,
        appeal=appeal
    )

    db.close()

    # 8. Final result
    return {
        "status": "ok",
        "claim": claim_schema,
        "eob": eob_schema,
        "rule_violations": rule_violations,
        "underpayment": underpayment,
        "appeal": appeal,
        "carrier_analysis": carrier_analysis,
        "timeline": timeline
    }
