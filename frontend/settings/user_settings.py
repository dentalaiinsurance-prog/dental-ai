import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_user_settings(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/user", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_user_settings(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/user/save", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def user_settings_page(token):
    st.title("⚙️ User Settings")

    with st.spinner("Loading settings..."):
        settings = get_user_settings(token)

    if settings is None:
        st.error("Failed to load settings.")
        return

    st.subheader("Profile")

    name = st.text_input("Full Name", value=settings.get("name", ""))
    email = st.text_input("Email", value=settings.get("email", ""))
    role = settings.get("role", "Unknown")
    st.write(f"**Role:** {role}")

    st.write("---")

    st.subheader("Preferences")

    theme = st.selectbox(
        "Theme",
        ["Light", "Dark"],
        index=0 if settings.get("theme") == "light" else 1
    )

    notifications = st.multiselect(
        "Notifications",
        ["Claim Updates", "Payment Alerts", "Pre‑Auth Updates", "Appeal Updates", "System Alerts"],
        default=settings.get("notifications", [])
    )

    location = st.text_input("Default Location", value=settings.get("location", ""))

    st.write("---")

    st.subheader("Security")

    change_password = st.checkbox("Change Password")

    new_password = None
    if change_password:
        new_password = st.text_input("New Password", type="password")

    st.write("---")

    if st.button("Save Settings"):
        payload = {
            "name": name,
            "email": email,
            "theme": theme.lower(),
            "notifications": notifications,
            "location": location,
            "new_password": new_password
        }

        with st.spinner("Saving settings..."):
            result = save_user_settings(payload, token)

        if result is None:
            st.error("Failed to save settings.")
        else:
            st.success("Settings saved successfully!")
            st.rerun()

    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
