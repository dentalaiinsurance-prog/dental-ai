import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_notification_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/notifications/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_notification_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/notifications/update", headers=headers, json=payload)
    return r.status_code == 200


def notification_preferences_page(token):
    st.title("🔔 Notification Preferences")

    settings = get_notification_settings(token)
    if settings is None:
        st.error("Unable to load notification settings.")
        return

    st.subheader("Claim Alerts")
    claim_alerts = st.checkbox("Enable Claim Alerts", value=settings["claim_alerts"])
    claim_alert_severity = st.selectbox(
        "Minimum Severity to Notify",
        ["info", "warning", "critical"],
        index=["info", "warning", "critical"].index(settings.get("claim_alert_severity", "info"))
    )

    st.write("---")

    st.subheader("Payer Response Notifications")
    payer_notifications = st.checkbox(
        "Enable Payer Response Notifications",
        value=settings["payer_notifications"]
    )
    notify_on_era = st.checkbox("Notify on ERA", value=settings.get("notify_on_era", True))
    notify_on_eob = st.checkbox("Notify on EOB", value=settings.get("notify_on_eob", True))
    notify_on_denial = st.checkbox("Notify on Denial", value=settings.get("notify_on_denial", True))

    st.write("---")

    st.subheader("Automation Alerts")
    automation_alerts = st.checkbox(
        "Enable Automation Alerts",
        value=settings["automation_alerts"]
    )
    automation_severity = st.selectbox(
        "Minimum Automation Severity",
        ["success", "warning", "failure"],
        index=["success", "warning", "failure"].index(settings.get("automation_severity", "warning"))
    )

    st.write("---")

    st.subheader("Task Reminders")
    task_reminders = st.checkbox("Enable Task Reminders", value=settings["task_reminders"])
    daily_digest = st.checkbox("Enable Daily Task Digest", value=settings.get("daily_digest", True))
    reminder_time = st.time_input("Daily Digest Time", value=settings.get("reminder_time"))

    st.write("---")

    st.subheader("Document Notifications")
    document_uploads = st.checkbox(
        "Notify on Document Uploads",
        value=settings["document_uploads"]
    )
    notify_on_eob_upload = st.checkbox(
        "Notify on EOB Upload",
        value=settings.get("notify_on_eob_upload", True)
    )
    notify_on_era_upload = st.checkbox(
        "Notify on ERA Upload",
        value=settings.get("notify_on_era_upload", True)
    )

    st.write("---")

    st.subheader("Delivery Channels")
    in_app = st.checkbox("In‑App Notifications", value=settings["in_app"])
    email = st.checkbox("Email Notifications", value=settings["email"])
    sms = st.checkbox("SMS Notifications", value=settings["sms"])
    push = st.checkbox("Push Notifications", value=settings["push"])

    st.write("---")

    if st.button("Save Notification Preferences"):
        payload = {
            "claim_alerts": claim_alerts,
            "claim_alert_severity": claim_alert_severity,
            "payer_notifications": payer_notifications,
            "notify_on_era": notify_on_era,
            "notify_on_eob": notify_on_eob,
            "notify_on_denial": notify_on_denial,
            "automation_alerts": automation_alerts,
            "automation_severity": automation_severity,
            "task_reminders": task_reminders,
            "daily_digest": daily_digest,
            "reminder_time": str(reminder_time),
            "document_uploads": document_uploads,
            "notify_on_eob_upload": notify_on_eob_upload,
            "notify_on_era_upload": notify_on_era_upload,
            "in_app": in_app,
            "email": email,
            "sms": sms,
            "push": push
        }

        if update_notification_settings(payload, token):
            st.success("Notification preferences updated.")
        else:
            st.error("Failed to update notification preferences.")
