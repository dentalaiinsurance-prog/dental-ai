import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_payer_notifications(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/notifications/payer/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def acknowledge_notification(notification_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/notifications/payer/acknowledge",
        headers=headers,
        json={"notification_id": notification_id}
    )
    return r.status_code == 200


def dismiss_notification(notification_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/notifications/payer/dismiss",
        headers=headers,
        json={"notification_id": notification_id}
    )
    return r.status_code == 200


def payer_response_notifications_page(token):
    st.title("📨 Payer Response Notifications")

    # -------------------------
    # Load Notifications
    # -------------------------
    notifications = get_payer_notifications(token)

    if notifications is None or len(notifications) == 0:
        st.info("No payer notifications at this time.")
        return

    st.subheader("Incoming Payer Responses")

    for n in notifications:
        icon = {
            "payment": "💵",
            "denial": "❌",
            "underpayment": "⚠️",
            "info_request": "📄",
            "correction": "🔁",
            "era": "📑",
            "eob": "📘"
        }.get(n["type"], "📨")

        with st.expander(f"{icon} {n['title']} — Claim {n['claim_id']}"):
            st.write(f"**Timestamp:** {n['timestamp']}")
            st.write(f"**Payer:** {n['payer_name']}")
            st.write(f"**Type:** {n['type'].title()}")
            st.write(f"**Message:** {n['message']}")

            if n.get("document_id"):
                st.write(f"**Document ID:** {n['document_id']} (view in Attachment Viewer)")

            col1, col2 = st.columns(2)

            if col1.button(f"Acknowledge {n['notification_id']}", key=f"ack_{n['notification_id']}"):
                if acknowledge_notification(n["notification_id"], token):
                    st.success("Notification acknowledged.")
                else:
                    st.error("Failed to acknowledge notification.")

            if col2.button(f"Dismiss {n['notification_id']}", key=f"dismiss_{n['notification_id']}"):
                if dismiss_notification(n["notification_id"], token):
                    st.success("Notification dismissed.")
                else:
                    st.error("Failed to dismiss notification.")
