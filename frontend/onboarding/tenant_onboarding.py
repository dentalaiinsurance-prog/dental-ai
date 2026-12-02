import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def create_tenant(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/tenant/create", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def invite_staff(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/tenant/invite_staff", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def add_location(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/tenant/add_location", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def set_billing_plan(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/tenant/set_plan", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def tenant_onboarding_page(token):
    st.title("🏢 Tenant Onboarding")

    st.subheader("Step 1 — Create Tenant")

    tenant_name = st.text_input("Tenant Name (Office or DSO)")
    admin_email = st.text_input("Admin Email")

    if st.button("Create Tenant"):
        payload = {
            "tenant_name": tenant_name,
            "admin_email": admin_email
        }
        with st.spinner("Creating tenant..."):
            result = create_tenant(payload, token)

        if result:
            st.success("Tenant created successfully!")
            st.session_state["tenant_id"] = result["tenant_id"]
        else:
            st.error("Failed to create tenant.")

    st.write("---")

    st.subheader("Step 2 — Add Location")

    if "tenant_id" in st.session_state:
        location_name = st.text_input("Location Name")
        address = st.text_input("Address")

        if st.button("Add Location"):
            payload = {
                "tenant_id": st.session_state["tenant_id"],
                "location_name": location_name,
                "address": address
            }
            with st.spinner("Adding location..."):
                result = add_location(payload, token)

            if result:
                st.success("Location added!")
            else:
                st.error("Failed to add location.")

    st.write("---")

    st.subheader("Step 3 — Invite Staff")

    if "tenant_id" in st.session_state:
        staff_email = st.text_input("Staff Email")
        role = st.selectbox("Role", ["Admin", "Provider", "Billing", "Front Desk"])

        if st.button("Invite Staff"):
            payload = {
                "tenant_id": st.session_state["tenant_id"],
                "email": staff_email,
                "role": role
            }
            with st.spinner("Inviting staff..."):
                result = invite_staff(payload, token)

            if result:
                st.success("Staff invited!")
            else:
                st.error("Failed to invite staff.")

    st.write("---")

    st.subheader("Step 4 — Select Billing Plan")

    if "tenant_id" in st.session_state:
        plan = st.selectbox("Choose Plan", ["Basic", "Pro", "Enterprise"])

        if st.button("Set Billing Plan"):
            payload = {
                "tenant_id": st.session_state["tenant_id"],
                "plan": plan
            }
            with st.spinner("Setting billing plan..."):
                result = set_billing_plan(payload, token)

            if result:
                st.success("Billing plan set!")
            else:
                st.error("Failed to set plan.")

    st.write("---")

    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
