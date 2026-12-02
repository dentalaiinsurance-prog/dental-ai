import streamlit as st

# 1️⃣ Require login
token = st.session_state.get("access_token")
role = st.session_state.get("role")

if not token:
    st.warning("You are not logged in.")
    st.stop()

# ---- PAGE CONTENT ----
st.title("🚪 Logout")

st.write("Click the button below to securely log out of your account.")

if st.button("Logout"):
    # Clear all session data
    st.session_state.clear()

    # Redirect user to login page
    st.success("You have been logged out.")
    st.switch_page("pages/Auth.py")
