import streamlit as st
import requests
import time

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_alerts(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/alerts", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# ALERT CARD UI
# -------------------------
def alert_card(alert):
    severity = alert.get("severity", "info")
    claim_id = alert.get("claim_id", "")
    message = alert.get("message", "")
    timestamp = alert.get("timestamp", "")
    category = alert.get("category", "")

    color_map = {
        "info": "#4A90E2",
        "warning": "#F5A623",
        "error": "#D0021B"
    }

    border_color = color_map.get(severity, "#4A90E2")

    st.markdown(
        f"""
        <div style="
            padding: 14px;
            margin-bottom: 12px;
            border-left: 6px solid {border_color};
            background-color: #f9f9f9;
            border-radius: 6px;
        ">
            <strong>{category}</strong><br>
            {message}<br>
            <small>{timestamp}</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(f"Open Claim {claim_id}", key=f"open_{claim_id}_{timestamp}"):
        st.session_state["claim"] = {"id": claim_id}
        st.session_state["page"] = "Claim Overview"
        st.rerun()

# -------------------------
# MAIN PAGE
# -------------------------
def claim_alerts_page(token):
    st.title("🚨 Real-Time Claim Alerts")

    auto_refresh = st.checkbox("Auto-refresh every 10 seconds", value=False)

    if st.button("Refresh Now"):
        alerts = get_alerts(token)
        if alerts is None:
            st.error("Failed to load alerts.")
        else:
            for alert in alerts:
                alert_card(alert)

    if auto_refresh:
        placeholder = st.empty()
        while True:
            with placeholder.container():
                alerts = get_alerts(token)
                if alerts is None:
                    st.error("Failed to load alerts.")
                else:
                    for alert in alerts:
                        alert_card(alert)
            time.sleep(10)
    else:
        alerts = get_alerts(token)
        if alerts is None:
            st.error("Failed to load alerts.")
        else:
            for alert in alerts:
                alert_card(alert)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
