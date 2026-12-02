import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_routing_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/automation/routing", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_routing_rule(condition_key, condition_value, destination, priority, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "condition_key": condition_key,
        "condition_value": condition_value,
        "destination": destination,
        "priority": priority
    }
    r = requests.post(f"{API_BASE}/automation/routing/create", headers=headers, json=payload)
    return r.status_code == 200


def delete_routing_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/automation/routing/delete/{rule_id}", headers=headers)
    return r.status_code == 200


def claim_auto_routing_page(token):
    st.title("Automation — Claim Auto‑Routing")

    st.subheader("Create Routing Rule")

    condition_key = st.selectbox(
        "Condition Type",
        ["payer", "clinic", "provider", "claim_type", "status"]
    )

    condition_value = st.text_input("Condition Value")
    destination = st.selectbox(
        "Route To",
        ["billing_team", "specialist", "automation_queue", "appeals_team"]
    )
    priority = st.selectbox("Priority", ["low", "medium", "high"])

    if st.button("Create Routing Rule"):
        if create_routing_rule(condition_key, condition_value, destination, priority, token):
            st.success("Routing rule created successfully.")
        else:
            st.error("Failed to create routing rule.")

    st.subheader("Existing Routing Rules")

    rules = get_routing_rules(token)

    if rules is None or len(rules) == 0:
        st.info("No routing rules found.")
        return

    for rule in rules:
        with st.expander(
            f"{rule['condition_key']} = {rule['condition_value']} → {rule['destination']} ({rule['priority']})"
        ):
            st.write(f"**Created At:** {rule['created_at']}")

            if st.button(f"Delete Rule {rule['id']}", key=f"delete_{rule['id']}"):
                if delete_routing_rule(rule["id"], token):
                    st.success("Routing rule deleted.")
                else:
                    st.error("Failed to delete rule.")
