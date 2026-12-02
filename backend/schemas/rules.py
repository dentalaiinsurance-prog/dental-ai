from pydantic import BaseModel
from typing import Optional

class RuleViolation(BaseModel):
    rule_id: str
    description: str
    severity: str
    recommended_action: Optional[str] = None
