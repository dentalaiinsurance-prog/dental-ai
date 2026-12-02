import requests
from typing import Dict, Any, List
from fastapi import APIRouter
from events.event_dispatcher import event_dispatcher


# ============================================================
# WEBHOOK DISPATCHER
# ============================================================

class WebhookDispatcher:
    """
    Sends automation events to external systems (Slack, Teams, Email, etc.)
    """

    def __init__(self):
        self.webhooks = {}  # clinic_id -> list of webhook URLs

    def add_webhook(self, clinic_id: str, url: str):
        if clinic_id not in self.webhooks:
            self.webhooks[clinic_id] = []
        self.webhooks[clinic_id].append(url)

    def get_webhooks(self, clinic_id: str) -> List[str]:
        return self.webhooks.get(clinic_id, [])

    def clear_webhooks(self, clinic_id: str):
        self.webhooks[clinic_id] = []

    def send_event(self, clinic_id: str, event: Dict[str, Any]):
        urls = self.get_webhooks(clinic_id)
        for url in urls:
            try:
                requests.post(url, json=event, timeout=3)
            except Exception:
                pass


webhook_dispatcher = WebhookDispatcher()


# ============================================================
# AUTOMATION EVENT → WEBHOOK INTEGRATION
# ============================================================

def push_events_to_webhooks(clinic_id: str):
    """
    Sends all pending events to all registered webhooks.
    """
    events = event_dispatcher.get_events(clinic_id)

    for event in events:
        webhook_dispatcher.send_event(clinic_id, event)


# ============================================================
# WEBHOOK API
# ============================================================

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])


@router.post("/{clinic_id}/add")
def add_webhook(clinic_id: str, payload: Dict[str, str]):
    url = payload.get("url")
    if not url:
        return {"status": "error", "message": "Missing webhook URL"}

    webhook_dispatcher.add_webhook(clinic_id, url)
    return {"status": "success", "message": "Webhook added"}


@router.get("/{clinic_id}")
def list_webhooks(clinic_id: str):
    return {
        "status": "success",
        "webhooks": webhook_dispatcher.get_webhooks(clinic_id)
    }


@router.post("/{clinic_id}/clear")
def clear_webhooks(clinic_id: str):
    webhook_dispatcher.clear_webhooks(clinic_id)
    return {"status": "success", "message": "Webhooks cleared"}


@router.post("/{clinic_id}/push")
def push_webhooks(clinic_id: str):
    push_events_to_webhooks(clinic_id)
    return {"status": "success", "message": "Events pushed to webhooks"}
