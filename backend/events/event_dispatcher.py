from typing import Dict, Any, List
from collections import defaultdict


class EventDispatcher:
    """
    Stores and dispatches real-time automation events per clinic.
    """

    def __init__(self):
        self.events = defaultdict(list)

    def push_event(self, clinic_id: str, event: Dict[str, Any]):
        self.events[clinic_id].append(event)

    def get_events(self, clinic_id: str) -> List[Dict[str, Any]]:
        return self.events.get(clinic_id, [])

    def clear_events(self, clinic_id: str):
        self.events[clinic_id] = []


event_dispatcher = EventDispatcher()
