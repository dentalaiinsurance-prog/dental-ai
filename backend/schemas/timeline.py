from pydantic import BaseModel
from typing import List

class TimelineEvent(BaseModel):
    timestamp: str
    event_type: str
    description: str

class ClaimTimeline(BaseModel):
    claim_id: str
    events: List[TimelineEvent]
