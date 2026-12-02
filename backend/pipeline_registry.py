from typing import Callable, Dict, Any, List
from logging_config import get_logger

logger = get_logger("registry")


class PipelineRegistry:
    """
    A dynamic registry for claim and patient pipeline steps.
    Allows runtime registration, overrides, and plugin-based automation.
    """

    def __init__(self):
        self.claim_steps: Dict[str, Callable[[str], Dict[str, Any]]] = {}
        self.patient_steps: Dict[str, Callable[[str], Dict[str, Any]]] = {}

    # ============================================================
    # CLAIM PIPELINE REGISTRATION
    # ============================================================

    def register_claim_step(self, name: str, func: Callable[[str], Dict[str, Any]]):
        self.claim_steps[name] = func
        logger.info({
            "event": "register_claim_step",
            "step": name,
            "message": "Claim pipeline step registered",
        })

    def unregister_claim_step(self, name: str):
        if name in self.claim_steps:
            del self.claim_steps[name]
            logger.info({
                "event": "unregister_claim_step",
                "step": name,
                "message": "Claim pipeline step removed",
            })

    def get_claim_steps(self) -> List[str]:
        return list(self.claim_steps.keys())

    # ============================================================
    # PATIENT PIPELINE REGISTRATION
    # ============================================================

    def register_patient_step(self, name: str, func: Callable[[str], Dict[str, Any]]):
        self.patient_steps[name] = func
        logger.info({
            "event": "register_patient_step",
            "step": name,
            "message": "Patient pipeline step registered",
        })

    def unregister_patient_step(self, name: str):
        if name in self.patient_steps:
            del self.patient_steps[name]
            logger.info({
                "event": "unregister_patient_step",
                "step": name,
                "message": "Patient pipeline step removed",
            })

    def get_patient_steps(self) -> List[str]:
        return list(self.patient_steps.keys())

    # ============================================================
    # EXECUTION HELPERS
    # ============================================================

    def execute_claim_step(self, step: str, claim_id: str) -> Dict[str, Any]:
        func = self.claim_steps.get(step)
        if not func:
            logger.error({
                "event": "unknown_claim_step",
                "step": step,
                "message": "Step not found in registry",
            })
            return {"step": step, "status": "unknown"}

        return func(claim_id)

    def execute_patient_step(self, step: str, patient_id: str) -> Dict[str, Any]:
        func = self.patient_steps.get(step)
        if not func:
            logger.error({
                "event": "unknown_patient_step",
                "step": step,
                "message": "Step not found in registry",
            })
            return {"step": step, "status": "unknown"}

        return func(patient_id)


# ============================================================
# GLOBAL REGISTRY INSTANCE
# ============================================================

pipeline_registry = PipelineRegistry()
