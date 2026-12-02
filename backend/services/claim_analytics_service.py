def generate_claim_analytics(db):
    claims = db.get("claims", {})
    statuses = db.get("claim_status", {})
    underpayments = db.get("underpayments", {})
    responses = db.get("responses", {})

    total_claims = len(claims)
    paid = sum(1 for s in statuses.values() if "paid" in s.lower())
    denied = sum(1 for s in statuses.values() if "denied" in s.lower())
    underpaid = len(underpayments)

    denial_reasons = {}
    for resp_list in responses.values():
        for resp in resp_list:
            reason = resp["response"]
            denial_reasons[reason] = denial_reasons.get(reason, 0) + 1

    analytics = {
        "total_claims": total_claims,
        "paid_claims": paid,
        "denied_claims": denied,
        "underpaid_claims": underpaid,
        "denial_reasons": denial_reasons,
        "insurances": list(set(resp["insurance"] for r in responses.values() for resp in r)),
        "ai_insights": f"Your denial rate is {denied}/{total_claims}. Consider reviewing common denial reasons."
    }

    return analytics
