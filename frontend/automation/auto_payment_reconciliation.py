import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_reconciliation_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/automation/reconciliation", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_reconciliation_rule(payer_id, auto_post, underpay_threshold, overpay_threshold, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "payer_id": payer_id,
        "auto_post": auto_post,
        "underpay_threshold": underpay_threshold,
        "overpay_threshold": overpay_threshold
    }
    r = requests.post(f"{API_BASE}/automation/reconciliation/create", headers=headers, json=payload)
    return r.status_code == 200


def delete_reconciliation_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/automation/reconciliation/delete/{rule_id}", headers=headers)
    return r.status_code == 200


def auto_payment_reconciliation_page(token):
    st.title("Automation — Auto‑Payment Reconciliation")

    st.subheader("Create Reconciliation Rule")

    payer_id = st.text_input("Payer ID")
    auto_post = st.selectbox("Auto‑Post Payments", ["yes", "no"])
    underpay_threshold = st.number_input(
        "Underpayment Threshold ($)",
        min_value=0.0,
        step=0.01
    )
    overpay_threshold = st.number_input(
        "Overpayment Threshold ($)",
        min_value=0.0,
        step=0.01
    )

    if st.button("Create Reconciliation Rule"):
        if create_reconciliation_rule(
            payer_id,
            auto_post,
            underpay_threshold,
            overpay_threshold,
            token
        ):
            st.success("Reconciliation rule created successfully.")
        else:
            st.error("Failed to create reconciliation rule.")

    st.subheader("Existing Reconciliation Rules")

    rules = get_reconciliation_rules(token)

    if rules is None or len(rules) == 0:
        st.info("No reconciliation rules found.")
        return

    for rule in rules:
        with st.expander(
            f"Payer {rule['payer_id']} — Auto‑Post: {rule['auto_post']} — Underpay < ${rule['underpay_threshold']} — Overpay > ${rule['overpay_threshold']}"
        ):
            st.write(f"**Created At:** {rule['created_at']}")

            if st.button(f"Delete Rule {rule['id']}", key=f"delete_{rule['id']}"):
                if delete_reconciliation_rule(rule["id"], token):
                    st.success("Reconciliation rule deleted.")
                else:
                    st.error("Failed to delete rule.")
