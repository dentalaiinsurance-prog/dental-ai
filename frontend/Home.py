import streamlit as st

# Import all views
from login_view import show_login_view
from eob_view import show_eob_view
from rules_view import show_rules_view
from rule_editor_view import show_rule_editor_view
from dashboard_view import show_dashboard_view
from settings_view import show_settings_view

# -----------------------------
# SESSION STATE INITIALIZATION
# -----------------------------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "role" not in st.session_state:
    st.session_state.role = None

if "token" not in st.session_state:
    st.session_state.token = None

# -----------------------------
# SIDEBAR NAVIGATION
# -----------------------------
def show_sidebar():
    st.sidebar.title("Navigation")

    if st.session_state.authenticated:
        page = st.sidebar.radio(
            "Go to:",
            [
                "Dashboard",
                "EOB Viewer",
                "Rules Checker",
                "Rule Editor",
                "Settings",
                "Logout"
            ]
        )
        return page
    else:
        return "Login"

# -----------------------------
# PAGE ROUTING
# -----------------------------
def main():
    page = show_sidebar()

    if page == "Login":
        show_login_view()

    elif page == "Dashboard":
        show_dashboard_view()

    elif page == "EOB Viewer":
        show_eob_view()

    elif page == "Rules Checker":
        show_rules_view()

    elif page == "Rule Editor":
        if st.session_state.role == "admin":
            show_rule_editor_view()
        else:
            st.error("Access denied — Admins only.")

    elif page == "Settings":
        show_settings_view()

    elif page == "Logout":
        st.session_state.authenticated = False
        st.session_state.role = None
        st.session_state.token = None
        st.success("Logged out successfully.")
        st.experimental_rerun()

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    main()
