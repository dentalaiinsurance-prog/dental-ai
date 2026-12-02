from datetime import datetime
from schemas.timeline import TimelineEvent, ClaimTimeline
from schemas.claim_intake import ClaimIntake
from schemas.eob import EOBData
from schemas.rules import RuleViolation
from schemas.underpayment import UnderpaymentResult
from schemas.appeals import AppealLetter

def build_timeline(
    claim: ClaimIntake,
    eob: EOBData = None,
    rule_violations: list[RuleViolation] = None,
    underpayment: UnderpaymentResult = None,
    appeal: AppealLetter = None
):
    events = []

    # Claim intake
    events.append(
        TimelineEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type="claim_intake",
            description=f"Claim {claim.claim_id} received for patient {claim.patient_id}."
        )
    )

    # EOB received
    if eob:
        events.append(
            TimelineEvent(
                timestamp=datetime.utcnow().isoformat(),
                event_type="eob_received",
                description=f"EOB received from carrier {eob.carrier_id}."
            )
        )

    # Rule violations
    if rule_violations:
        for rv in rule_violations:
            events.append(
                TimelineEvent(
                    timestamp=datetime.utcnow().isoformat(),
                    event_type="rule_violation",
                    description=f"Rule {rv.rule_id}: {rv.description}"
                )
            )

    # Underpayment
    if underpayment and underpayment.total_underpaid > 0:
        events.append(
            TimelineEvent(
                timestamp=datetime.utcnow().isoformat(),
                event_type="underpayment_detected",
                description=f"Underpayment detected: ${underpayment.total_underpaid:.2f}"
            )
        )

    # Appeal generated
    if appeal:
        events.append(
            TimelineEvent(
                timestamp=datetime.utcnow().isoformat(),
                event_type="appeal_generated",
                description=f"Appeal letter generated for claim {appeal.claim_id}."
            )
        )

    return ClaimTimeline(
        claim_id=claim.claim_id,
        events=events
    )
