from pydantic import BaseModel
from typing import Any, Dict

class TreatmentPlanResponse(BaseModel):
    pipeline: Dict[str, Any]
    pms_export: Dict[str, Any]
