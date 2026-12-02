# backend/services/claim_matcher.py

class ClaimMatcher:
    def __init__(self, claim_json, eob_json):
        self.claim = claim_json
        self.eob = eob_json

    def match_patient(self):
        claim_name = self.claim.get("patient_name", "").lower()
        eob_name = self.eob.get("patient", "").lower()
        return claim_name in eob_name or eob_name in claim_name

    def match_subscriber(self):
        return self.claim.get("subscriber_id") == self.eob.get("subscriber_id")

    def match_claim_number(self):
        return self.claim.get("claim_number") == self.eob.get("claim_number")

    def match_procedures(self):
        claim_codes = {p["cdt_code"] for p in self.claim.get("procedures", [])}
        eob_codes = {p["cdt_code"] for p in self.eob.get("procedures", [])}
        return claim_codes.intersection(eob_codes)

    def detect_underpayment(self):
        total_allowed = self.eob.get("allowed_amount", 0)
        total_paid = self.eob.get("paid_amount", 0)
        difference = total_allowed - total_paid

        return {
            "allowed": total_allowed,
            "paid": total_paid,
            "difference": difference,
            "underpaid": difference > 0
        }

    def run(self):
        return {
            "patient_match": self.match_patient(),
            "subscriber_match": self.match_subscriber(),
            "claim_number_match": self.match_claim_number(),
            "matched_procedures": list(self.match_procedures()),
            "payment_analysis": self.detect_underpayment()
        }
