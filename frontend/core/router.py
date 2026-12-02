import streamlit as st

from core.navigation import render_sidebar, render_top_header

# Import all modules
from core.claim_overview import claim_overview_page
from appeals.claim_appeals import claim_appeals_page
from ai.denial_prediction import denial_prediction_page
from ai.revenue_forecasting import revenue_forecasting_page
from ai.cdt_coding_ai import cdt_coding_ai_page
from ai.documentation_ai import documentation_ai_page
from analytics.production_dashboard import production_dashboard_page
from settings.user_settings import user_settings_page
from audit.audit_log_viewer import audit_log_viewer_page
from billing.subscription_manager import subscription_manager_page

def router(token, tenant_name):
    # Theme
    theme = st.session_state.get("theme", "light")

    # Header
    render_top_header(tenant_name, theme)

    # Sidebar
    page = render_sidebar()

    # Routing
    if page == "Dashboard":
        st.write("Dashboard coming soon.")

    elif page == "Claim Overview":
        claim_overview_page(token)

    elif page == "Appeals":
        claim_appeals_page(token)

    elif page == "AI Tools":
        st.subheader("AI Tools")
        st.write("Choose an AI module:")
        ai_choice = st.selectbox(
            "AI Modules",
            ["Denial Prediction", "Revenue Forecasting", "CDT Coding AI", "Documentation AI"]
        )
        if ai_choice == "Denial Prediction":
            denial_prediction_page(token)
        elif ai_choice == "Revenue Forecasting":
            revenue_forecasting_page(token)
        elif ai_choice == "CDT Coding AI":
            cdt_coding_ai_page(token)
        elif ai_choice == "Documentation AI":
            documentation_ai_page(token)

    elif page == "Analytics":
        production_dashboard_page(token)

    elif page == "Billing":
        subscription_manager_page(token)

    elif page == "Settings":
        user_settings_page(token)

    elif page == "Audit Logs":
        audit_log_viewer_page(token)

    else:
        st.write("Module not implemented yet.")
