import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_payers(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/settings/payers/list", headers=headers)
    return r.json() if r.status_code == 200 else None


def update_payer(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/payers/update", headers=headers, json=payload)
    return r.status_code == 200


def create_payer(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/settings/payers/create", headers=headers, json=payload)
    return r.status_code == 200


def payer_settings_page(token):
    st.title("🏦 Payer Settings")

    # -------------------------
    # Existing Payers
    # -------------------------
    st.subheader("Existing Payers")

    payers = get_payers(token)
    if payers is None:
        st.error("Unable to load payer list.")
        return

    for p in payers:
        with st.expander(f"{p['name']} — {p['payer_id']}"):
            st.write(f"**Payer ID:** {p['payer_id']}")

            name = st.text_input(f"Payer Name {p['payer_id']}", p["name"])
            fee_schedule = st.text_input(f"Fee Schedule {p['payer_id']}", p.get("fee_schedule", ""))
            routing_rules = st.text_area(
                f"Routing Rules {p['payer_id']}",
                p.get("routing_rules", "")
            )
            automation_rules = st.text_area(
                f"Automation Rules {p['payer_id']}",
                p.get("automation_rules", "")
            )
            denial_mapping = st.text_area(
                f"Denial Reason Mapping {p['payer_id']}",
                p.get("denial_mapping", "")
            )
            underpayment_threshold = st.number_input(
                f"Underpayment Threshold {p['payer_id']}",
                min_value=0.0,
                value=float(p.get("underpayment_threshold", 0.0))
            )
            appeal_requirements = st.text_area(
                f"Appeal Requirements {p['payer_id']}",
                p.get("appeal_requirements", "")
            )

            if st.button(f"Save {p['payer_id']}", key=f"save_{p['payer_id']}"):
                payload = {
                    "payer_id": p["payer_id"],
                    "name": name,
                    "fee_schedule": fee_schedule,
                    "routing_rules": routing_rules,
                    "automation_rules": automation_rules,
                    "denial_mapping": denial_mapping,
                    "underpayment_threshold": underpayment_threshold,
                    "appeal_requirements": appeal_requirements
                }
                if update_payer(payload, token):
                    st.success("Payer updated.")
                else:
                    st.error("Failed to update payer.")

    st.write("---")

    # -------------------------
    # Add New Payer
    # -------------------------
    st.subheader("Add New Payer")

    new_name = st.text_input("New Payer Name")
    new_fee_schedule = st.text_input("Fee Schedule")
    new_routing_rules = st.text_area("Routing Rules")
    new_automation_rules = st.text_area("Automation Rules")
    new_denial_mapping = st.text_area("Denial Reason Mapping")
    new_underpayment_threshold = st.number_input("Underpayment Threshold", min_value=0.0, value=0.0)
    new_appeal_requirements = st.text_area("Appeal Requirements")

    if st.button("Create Payer"):
        payload = {
            "name": new_name,
            "fee_schedule": new_fee_schedule,
            "routing_rules": new_routing_rules,
            "automation_rules": new_automation_rules,
            "denial_mapping": new_denial_mapping,
            "underpayment_threshold": new_underpayment_threshold,
            "appeal_requirements": new_appeal_requirements
        }
        if create_payer(payload, token):
            st.success("Payer created successfully.")
        else:
            st.error("Failed to create payer.")
