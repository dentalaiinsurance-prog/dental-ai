import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_alerts(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/alerts/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def acknowledge_alert(alert_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/alerts/acknowledge", headers=headers, json={"alert_id": alert_id})
    return r.status_code == 200


def dismiss_alert(alert_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/alerts/dismiss", headers=headers, json={"alert_id": alert_id})
    return r.status_code == 200


def claim_alerts_page(token):
    st.title("🚨 Claim Alerts")

    # -------------------------
    # Load Alerts
    # -------------------------
    alerts = get_alerts(token)

    if alerts is None or len(alerts) == 0:
        st.info("No active alerts.")
        return

    st.subheader("Active Alerts")

    for alert in alerts:
        severity_color = {
            "info": "🔵",
            "warning": "🟡",
            "critical": "🔴"
        }.get(alert["severity"], "⚪")

        with st.expander(f"{severity_color} {alert['title']} — Claim {alert['claim_id']}"):
            st.write(f"**Timestamp:** {alert['timestamp']}")
            st.write(f"**Severity:** {alert['severity'].title()}")
            st.write(f"**Category:** {alert['category']}")
            st.write(f"**Message:** {alert['message']}")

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
