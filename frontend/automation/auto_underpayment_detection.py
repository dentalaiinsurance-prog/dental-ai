import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_underpayment_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/automation/underpayment", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_underpayment_rule(payer_id, threshold_amount, auto_appeal, route_to, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "payer_id": payer_id,
        "threshold_amount": threshold_amount,
        "auto_appeal": auto_appeal,
        "route_to": route_to
    }
    r = requests.post(f"{API_BASE}/automation/underpayment/create", headers=headers, json=payload)
    return r.status_code == 200


def delete_underpayment_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/automation/underpayment/delete/{rule_id}", headers=headers)
    return r.status_code == 200


def auto_underpayment_detection_page(token):
    st.title("Automation — Auto‑Underpayment Detection")

    st.subheader("Create Underpayment Rule")

    payer_id = st.text_input("Payer ID")
    threshold_amount = st.number_input(
        "Underpayment Threshold ($)",
        min_value=0.0,
        step=0.01
    )

    auto_appeal = st.selectbox(
        "Auto‑Generate Appeal",
        ["yes", "no"]
    )

    route_to = st.selectbox(
        "Route Underpayment To",
        ["billing_team", "supervisor", "appeals_team"]
    )

    if st.button("Create Underpayment Rule"):
        if create_underpayment_rule(
            payer_id,
            threshold_amount,
            auto_appeal,
            route_to,
            token
        ):
            st.success("Underpayment rule created successfully.")
        else:
            st.error("Failed to create underpayment rule.")

    st.subheader("Existing Underpayment Rules")

    rules = get_underpayment_rules(token)

    if rules is None or len(rules) == 0:
        st.info("No underpayment rules found.")
        return

    for rule in rules:
        with st.expander(
            f"Payer {rule['payer_id']} — Threshold: ${rule['threshold_amount']} — Auto‑Appeal: {rule['auto_appeal']} — Route: {rule['route_to']}"
        ):
            st.write(f"**Created At:** {rule['created_at']}")

            if st.button(f"Delete Rule {rule['id']}", key=f"delete_{rule['id']}"):
                if delete_underpayment_rule(rule["id"], token):
                    st.success("Underpayment rule deleted.")
                else:
                    st.error("Failed to delete rule.")
