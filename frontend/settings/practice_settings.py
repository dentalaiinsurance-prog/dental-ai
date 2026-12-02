import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_practice_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/practice/get", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_practice_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/practice/update", headers=headers, json=payload)
    return r.status_code == 200


def practice_settings_page(token):
    st.title("🏥 Practice Settings")

    settings = get_practice_settings(token)
    if settings is None:
        st.error("Unable to load practice settings.")
        return

    st.subheader("Practice Information")

    name = st.text_input("Practice Name", settings["name"])
    address = st.text_input("Address", settings["address"])
    npi = st.text_input("Practice NPI", settings["npi"])
    tin = st.text_input("Tax ID (TIN)", settings["tin"])

    st.write("---")

    st.subheader("Provider Information")

    providers = settings.get("providers", [])
    for p in providers:
        with st.expander(f"{p['name']} — NPI {p['npi']}"):
            p["name"] = st.text_input(f"Provider Name {p['provider_id']}", p["name"])
            p["npi"] = st.text_input(f"Provider NPI {p['provider_id']}", p["npi"])

    st.write("---")

    st.subheader("Default Settings")

    default_fee_schedule = st.text_input("Default CDT Fee Schedule", settings["default_fee_schedule"])
    default_payer = st.text_input("Default Payer", settings["default_payer"])
    default_routing = st.text_area("Default Claim Routing Rules", settings["default_routing_rules"])
    default_notifications = st.text_area("Default Notification Preferences", settings["default_notifications"])

    if st.button("Save Settings"):
        payload = {
            "name": name,
            "address": address,
            "npi": npi,
            "tin": tin,
            "providers": providers,
            "default_fee_schedule": default_fee_schedule,
            "default_payer": default_payer,
            "default_routing_rules": default_routing,
            "default_notifications": default_notifications
        }
        if update_practice_settings(payload, token):
            st.success("Practice settings updated.")
        else:
            st.error("Failed to update settings.")
