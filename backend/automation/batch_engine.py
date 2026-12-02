from typing import List, Dict, Any
from automation.engine_router import automation_engine_router


class BatchAutomationEngine:
    """
    Runs automation on multiple claims for a clinic.
    """

    def run_batch(self, clinic_id: str, claim_ids: List[str]) -> Dict[str, Any]:
        results = []

        for claim_id in claim_ids:
            try:
                result = automation_engine_router.run_claim_automation(clinic_id, claim_id)
                results.append({
                    "claim_id": claim_id,
                    "status": "success",
                    "result": result
                })
            except Exception as e:
                results.append({
                    "claim_id": claim_id,
                    "status": "error",
                    "error": str(e)
                })

        return {
            "clinic_id": clinic_id,
            "total_claims": len(claim_ids),
            "results": results
        }


batch_automation_engine = BatchAutomationEngine()
