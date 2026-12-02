from backend.claims.status import update_claim_status

@router.get("/run/{claim_id}")
def run_automation(claim_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        return {"error": "Claim not found"}

    eob = claim.eob
    if not eob:
        return {"error": "No EOB uploaded"}

    extracted_data = {
        "raw_text": eob.raw_text,
        "denial_reasons": eob.extracted_data.get("denial_reasons", [])
    }

    analysis = analyze_eob(extracted_data)

    # Auto-status logic
    if any(r["type"] == "denial" for r in analysis["results"]):
        update_claim_status(db, claim, "denied")
    elif any(r["type"] == "underpayment" for r in analysis["results"]):
        update_claim_status(db, claim, "underpaid")
    else:
        update_claim_status(db, claim, "paid")

    return analysis

