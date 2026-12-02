from typing import Dict, Any, List
from collections import defaultdict
from fastapi import APIRouter
from automation.engine_router import automation_engine_router


# ============================================================
# EVENT DISPATCHER (STORAGE + PUSH + FETCH)
# ============================================================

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


# ============================================================
# AUTOMATION ENGINE HOOK
# Inject events into automation results
# ============================================================

def run_automation_with_events(clinic_id: str, claim_id: str) -> Dict[str, Any]:
    """
    Wraps the automation engine and pushes events automatically.
    """

    result = automation_engine_router.run_claim_automation(clinic_id, claim_id)

    for step in result.get("results", []):
        event_dispatcher.push_event(clinic_id, {
            "claim_id": claim_id,
            "step": step.get("step"),
            "result": step
        })

    return result


# ============================================================
# EVENT API (GET + CLEAR)
# ============================================================

router = APIRouter(prefix="/events", tags=["Events"])


@router.get("/{clinic_id}")
def get_events(clinic_id: str):
    return {
        "status": "success",
        "events": event_dispatcher.get_events(clinic_id)
    }


@router.post("/{clinic_id}/clear")
def clear_events(clinic_id: str):
    event_dispatcher.clear_events(clinic_id)
    return {
        "status": "success",
        "message": "Events cleared"
    }
