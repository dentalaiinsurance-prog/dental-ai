import streamlit as st
import requests
import json

API_BASE = "http://localhost:8000"


def test_webhook(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/webhooks/test", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def register_source(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/integrations/webhooks/register_source", headers=headers, json=payload)
    return r.json() if r.status_code == 200 else None


def get_logs(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/integrations/webhooks/logs", headers=headers)
    return r.json() if r.status_code == 200 else None


def webhook_listener_page(token):
    st.title("📡 Webhook Listener")

    # -------------------------
    # Register Webhook Source
    # -------------------------
    st.subheader("Register Webhook Source")

    source_name = st.text_input("Source Name (e.g., Change Healthcare, Availity)")
    source_url = st.text_input("Source Callback URL")
    secret_key = st.text_input("Shared Secret Key")

    if st.button("Register Source"):
        payload = {
            "source_name": source_name,
            "callback_url": source_url,
            "secret_key": secret_key
        }
        result = register_source(payload, token)
        if result:
            st.success(f"Source registered: {result['status']}")
        else:
            st.error("Failed to register source.")

    st.write("---")

    # -------------------------
    # Test Webhook
    # -------------------------
    st.subheader("Test Webhook Delivery")

    test_payload = st.text_area("Webhook JSON Payload")

    if st.button("Send Test Webhook"):
        try:
            parsed = json.loads(test_payload)
        except:
            st.error("Invalid JSON.")
            return

        result = test_webhook(parsed, token)
        if result:
            st.success("Webhook processed successfully.")
            st.json(result)
        else:
            st.error("Webhook test failed.")

    st.write("---")

    # -------------------------
    # Webhook Logs
    # -------------------------
    st.subheader("Webhook Logs")

    logs = get_logs(token)
    if logs:
        for log in logs:
            with st.expander(f"{log['timestamp']} — {log['source']}"):
                st.write(f"**Event:** {log['event']}")
                st.write(f"**Status:** {log['status']}")
                st.write("**Payload:**")
                st.json(log["payload"])
    else:
        st.info("No webhook logs available.")
