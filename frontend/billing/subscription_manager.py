import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_subscription(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/billing/subscription", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def get_invoices(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/billing/invoices", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def update_plan(plan_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/billing/update_plan", json={"plan_id": plan_id}, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def open_billing_portal(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/billing/portal", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def subscription_manager_page(token):
    st.title("💳 Subscription & Billing")

    with st.spinner("Loading subscription..."):
        sub = get_subscription(token)

    if sub is None:
        st.error("Failed to load subscription.")
        return

    st.subheader("Current Plan")
    st.write(f"**Plan:** {sub.get('plan_name')}")
    st.write(f"**Price:** ${sub.get('price')}/month")
    st.write(f"**Status:** {sub.get('status')}")
    st.write(f"**Next Billing Date:** {sub.get('next_billing_date')}")

    st.write("---")

    st.subheader("Change Plan")

    plan_options = {
        "Basic": "plan_basic",
        "Pro": "plan_pro",
        "Enterprise": "plan_enterprise"
    }

    plan_choice = st.selectbox("Choose a plan", list(plan_options.keys()))

    if st.button("Update Plan"):
        with st.spinner("Updating plan..."):
            result = update_plan(plan_options[plan_choice], token)

        if result is None:
            st.error("Failed to update plan.")
        else:
            st.success("Plan updated!")
            st.rerun()

    st.write("---")

    st.subheader("Invoices")

    invoices = get_invoices(token)
    if invoices:
        df = pd.DataFrame(invoices)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No invoices found.")

    st.write("---")

    if st.button("Open Billing Portal"):
        portal = open_billing_portal(token)
        if portal:
            st.success("Billing portal opened!")
            st.write(portal.get("url"))
        else:
            st.error("Failed to open billing portal.")

    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
