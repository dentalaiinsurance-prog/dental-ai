import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_automation_alerts(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/alerts/automation/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def acknowledge_alert(alert_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/alerts/automation/acknowledge",
        headers=headers,
        json={"alert_id": alert_id}
    )
    return r.status_code == 200


def dismiss_alert(alert_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(
        f"{API_BASE}/alerts/automation/dismiss",
        headers=headers,
        json={"alert_id": alert_id}
    )
    return r.status_code == 200


def automation_alerts_page(token):
    st.title("🤖 Automation Alerts")

    # -------------------------
    # Load Alerts
    # -------------------------
    alerts = get_automation_alerts(token)

    if alerts is None or len(alerts) == 0:
        st.info("No automation alerts at this time.")
        return

    st.subheader("Automation Events")

    for alert in alerts:
        icon = {
            "success": "🟢",
            "warning": "🟡",
            "failure": "🔴"
        }.get(alert["severity"], "⚪")

        with st.expander(f"{icon} {alert['title']} — Module: {alert['module']}"):
            st.write(f"**Timestamp:** {alert['timestamp']}")
            st.write(f"**Module:** {alert['module']}")
            st.write(f"**Severity:** {alert['severity'].title()}")
            st.write(f"**Message:** {alert['message']}")

            if alert.get("claim_id"):
                st.write(f"**Claim ID:** {alert['claim_id']}")

            if alert.get("document_id"):
                st.write(f"**Document ID:** {alert['document_id']} (view in Attachment Viewer)")

            col1, col2 = st.columns(2)

            if col1.button(f"Acknowledge {alert['alert_id']}", key=f"ack_{alert['alert_id']}"):
                if acknowledge_alert(alert["alert_id"], token):
                    st.success("Alert acknowledged.")
                else:
                    st.error("Failed to acknowledge alert.")

            if col2.button(f"Dismiss {alert['alert_id']}", key=f"dismiss_{alert['alert_id']}"):
                if dismiss_alert(alert["alert_id"], token):
                    st.success("Alert dismissed.")
                else:
                    st.error("Failed to dismiss alert.")
