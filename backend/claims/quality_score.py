from sqlalchemy.orm import Session
from backend.db import models


def calculate_quality_score(db: Session, claim_id: int):
    """
    Calculate a quality score for a claim.
    Score range: 0–100
    """

    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        return None

    score = 100
    breakdown = {}

    # Attachments
    attachments = (
        db.query(models.ClaimAttachment)
        .filter(models.ClaimAttachment.claim_id == claim_id)
        .count()
    )
    if attachments == 0:
        score -= 15
        breakdown["attachments"] = -15
    else:
        breakdown["attachments"] = 0

    # Notes
    notes = (
        db.query(models.ClaimNote)
        .filter(models.ClaimNote.claim_id == claim_id)
        .count()
    )
    if notes == 0:
        score -= 10
        breakdown["notes"] = -10
    else:
        breakdown["notes"] = 0

    # Flags (negative impact)
    flags = (
        db.query(models.ClaimFlag)
        .filter(models.ClaimFlag.claim_id == claim_id)
        .count()
    )
    score -= flags * 5
    breakdown["flags"] = -(flags * 5)

    # SLA overdue
    overdue_slas = (
        db.query(models.ClaimSLA)
        .filter(models.ClaimSLA.claim_id == claim_id)
        .filter(models.ClaimSLA.status == "open")
        .filter(models.ClaimSLA.due_date < claim.updated_at)
        .count()
    )
    score -= overdue_slas * 10
    breakdown["sla_overdue"] = -(overdue_slas * 10)

    # Resubmissions (negative impact)
    resubmissions = (
        db.query(models.ClaimResubmitHistory)
        .filter(models.ClaimResubmitHistory.claim_id == claim_id)
        .count()
    )
    score -= resubmissions * 3
    breakdown["resubmissions"] = -(resubmissions * 3)

    # Appeals (negative impact)
    appeals = (
        db.query(models.ClaimAppeal)
        .filter(models.ClaimAppeal.claim_id == claim_id)
        .count()
    )
    score -= appeals * 4
    breakdown["appeals"] = -(appeals * 4)

    # Portal sync logs (positive impact)
    portal_logs = (
        db.query(models.PortalSyncLog)
        .filter(models.PortalSyncLog.claim_id == claim_id)
        .count()
    )
    if portal_logs > 0:
        score += 5
        breakdown["portal_sync"] = +5
    else:
        breakdown["portal_sync"] = 0

    # Minimum score floor
    if score < 0:
        score = 0

    return {
        "claim_id": claim_id,
        "score": score,
        "breakdown": breakdown
    }
