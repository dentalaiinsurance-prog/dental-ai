import streamlit as st

def show_settings_view():
    """Settings page for Dental AI Automation."""
    st.title("Settings ⚙️")
    st.info("Configure your Dental AI automation preferences and account settings.")

    st.subheader("User Preferences")
    theme = st.selectbox("Theme", ["Light", "Dark", "System Default"])
    notifications = st.checkbox("Enable Notifications", value=True)
    auto_update = st.checkbox("Enable Auto‑Updates", value=True)

    st.subheader("Account Information")
    username = st.text_input("Username", value="roman")
    email = st.text_input("Email", value="roman@example.com")

    st.subheader("System Configuration")
    api_endpoint = st.text_input("API Endpoint", value="https://api.dental-ai.local")
    timeout = st.slider("Request Timeout (seconds)", 5, 60, 15)

    if st.button("Save Settings"):
        st.success("Settings saved successfully!")
        st.write({
            "Theme": theme,
            "Notifications": notifications,
            "Auto‑Update": auto_update,
            "Username": username,
            "Email": email,
            "API Endpoint": api_endpoint,
            "Timeout": timeout
        })
