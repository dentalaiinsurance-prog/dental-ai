from typing import Dict, Any, List
from collections import defaultdict


class AnalyticsEngine:
    """
    Aggregates denial and underpayment analytics for dashboards.
    """

    def __init__(self):
        self.denial_records = []
        self.underpayment_records = []

    # ------------------------------------------------------------
    # INGEST AUTOMATION RESULT
    # ------------------------------------------------------------
    def ingest(self, automation_result: Dict[str, Any]):
        for step in automation_result.get("results", []):
            # Denial prediction
            if "prediction_score" in step:
                self.denial_records.append({
                    "claim_id": automation_result["claim_id"],
                    "payer": step["step"].split("_")[0],
                    "reason": step.get("predicted_reason"),
                    "score": step.get("prediction_score")
                })

            # Underpayment detection
            if "underpayment_detected" in step:
                self.underpayment_records.append({
                    "claim_id": automation_result["claim_id"],
                    "payer": step["step"].split("_")[0],
                    "allowed": step.get("allowed_amount"),
                    "paid": step.get("paid_amount"),
                    "underpaid": step.get("underpaid_amount"),
                    "detected": step.get("underpayment_detected")
                })

    # ------------------------------------------------------------
    # DENIAL SUMMARY
    # ------------------------------------------------------------
    def denial_summary(self):
        summary = defaultdict(lambda: defaultdict(int))

        for record in self.denial_records:
            payer = record["payer"]
            reason = record["reason"]
            summary[payer][reason] += 1

        return summary

    # ------------------------------------------------------------
    # UNDERPAYMENT SUMMARY
    # ------------------------------------------------------------
    def underpayment_summary(self):
        summary = defaultdict(lambda: {"count": 0, "total_underpaid": 0})

        for record in self.underpayment_records:
            payer = record["payer"]
            if record["detected"]:
                summary[payer]["count"] += 1
                summary[payer]["total_underpaid"] += record["underpaid"]

        return summary


analytics_engine = AnalyticsEngine()
