import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_followup_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/automation/followup", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_followup_rule(trigger_status, days_delay, action_type, escalation_level, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "trigger_status": trigger_status,
        "days_delay": days_delay,
        "action_type": action_type,
        "escalation_level": escalation_level
    }
    r = requests.post(f"{API_BASE}/automation/followup/create", headers=headers, json=payload)
    return r.status_code == 200


def delete_followup_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/automation/followup/delete/{rule_id}", headers=headers)
    return r.status_code == 200


def auto_followup_engine_page(token):
    st.title("Automation — Auto‑Followup Engine")

    st.subheader("Create Followup Rule")

    trigger_status = st.selectbox(
        "Trigger When Claim Status Is",
        ["submitted", "pending", "processing", "no_response", "denied", "partially_paid"]
    )

    days_delay = st.number_input("Days After Trigger", min_value=1, max_value=60, step=1)

    action_type = st.selectbox(
        "Automation Action",
        ["create_call_task", "create_email_task", "send_portal_message", "escalate"]
    )

    escalation_level = st.selectbox(
        "Escalation Level",
        ["none", "billing_team", "supervisor", "appeals_team"]
    )

    if st.button("Create Followup Rule"):
        if create_followup_rule(trigger_status, days_delay, action_type, escalation_level, token):
            st.success("Followup rule created successfully.")
        else:
            st.error("Failed to create followup rule.")

    st.subheader("Existing Followup Rules")

    rules = get_followup_rules(token)

    if rules is None or len(rules) == 0:
        st.info("No followup rules found.")
        return

    for rule in rules:
        with st.expander(
            f"{rule['trigger_status']} → {rule['action_type']} after {rule['days_delay']} days (Escalation: {rule['escalation_level']})"
        ):
            st.write(f"**Created At:** {rule['created_at']}")

            if st.button(f"Delete Rule {rule['id']}", key=f"delete_{rule['id']}"):
                if delete_followup_rule(rule["id"], token):
                    st.success("Followup rule deleted.")
                else:
                    st.error("Failed to delete rule.")
