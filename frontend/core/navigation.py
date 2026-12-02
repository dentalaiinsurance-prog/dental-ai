import streamlit as st

def render_sidebar():
    st.sidebar.title("Navigation")

    return st.sidebar.selectbox(
        "Go to:",
        [
            "Dashboard",
            "Claim Overview",
            "Pre‑Auth",
            "Appeals",
            "AI Tools",
            "Analytics",
            "Patients",
            "Clinical",
            "Inventory",
            "Staff",
            "Locations",
            "Billing",
            "Settings",
            "Audit Logs"
        ]
    )

def render_top_header(tenant_name, theme):
    header_color = "#2E6EF7" if theme == "light" else "#4C8BFF"

    st.markdown(
        f"""
        <div style="
            width: 100%;
            padding: 12px;
            background-color: {header_color};
            color: white;
            border-radius: 6px;
            margin-bottom: 15px;
        ">
            <h3 style="margin: 0;">{tenant_name} — Dental OS</h3>
        </div>
        """,
        unsafe_allow_html=True
    )
