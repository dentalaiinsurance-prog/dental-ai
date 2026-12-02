import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/settings", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def update_setting(key, value, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"key": key, "value": value}
    r = requests.post(f"{API_BASE}/admin/settings/update", headers=headers, json=payload)
    return r.status_code == 200


def system_settings_page(token):
    st.title("Admin — System Settings")

    settings = get_settings(token)

    if settings is None:
        st.error("Unable to load system settings.")
        return

    st.subheader("General Settings")
    general = settings.get("general", {})
    for key, value in general.items():
        new_val = st.text_input(f"{key}", value, key=f"general_{key}")
        if st.button(f"Update {key}", key=f"btn_general_{key}"):
            if update_setting(key, new_val, token):
                st.success("Setting updated.")
            else:
                st.error("Failed to update setting.")

    st.subheader("Billing Settings")
    billing = settings.get("billing", {})
    for key, value in billing.items():
        new_val = st.text_input(f"{key}", value, key=f"billing_{key}")
        if st.button(f"Update {key}", key=f"btn_billing_{key}"):
            if update_setting(key, new_val, token):
                st.success("Setting updated.")
            else:
                st.error("Failed to update setting.")

    st.subheader("Automation Settings")
    automation = settings.get("automation", {})
    for key, value in automation.items():
        new_val = st.text_input(f"{key}", value, key=f"automation_{key}")
        if st.button(f"Update {key}", key=f"btn_automation_{key}"):
            if update_setting(key, new_val, token):
                st.success("Setting updated.")
            else:
                st.error("Failed to update setting.")

    st.subheader("Notification Settings")
    notifications = settings.get("notifications", {})
    for key, value in notifications.items():
        new_val = st.text_input(f"{key}", value, key=f"notifications_{key}")
        if st.button(f"Update {key}", key=f"btn_notifications_{key}"):
            if update_setting(key, new_val, token):
                st.success("Setting updated.")
            else:
                st.error("Failed to update setting.")

    st.subheader("Security Settings")
    security = settings.get("security", {})
    for key, value in security.items():
        new_val = st.text_input(f"{key}", value, key=f"security_{key}")
        if st.button(f"Update {key}", key=f"btn_security_{key}"):
            if update_setting(key, new_val, token):
                st.success("Setting updated.")
            else:
                st.error("Failed to update setting.")
