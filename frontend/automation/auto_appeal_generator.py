import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_appeal_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/automation/appeals", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_appeal_rule(denial_code, template_id, auto_escalate, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "denial_code": denial_code,
        "template_id": template_id,
        "auto_escalate": auto_escalate
    }
    r = requests.post(f"{API_BASE}/automation/appeals/create", headers=headers, json=payload)
    return r.status_code == 200


def delete_appeal_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/automation/appeals/delete/{rule_id}", headers=headers)
    return r.status_code == 200


def auto_appeal_generator_page(token):
    st.title("Automation — Auto‑Appeal Generator")

    st.subheader("Create Appeal Rule")

    denial_code = st.text_input("Denial Code (e.g., CO‑197, PR‑1, OA‑23)")
    template_id = st.text_input("Template ID")
    auto_escalate = st.selectbox(
        "Auto‑Escalate Level",
        ["none", "billing_team", "supervisor", "appeals_team"]
    )

    if st.button("Create Appeal Rule"):
        if create_appeal_rule(denial_code, template_id, auto_escalate, token):
            st.success("Appeal rule created successfully.")
        else:
            st.error("Failed to create appeal rule.")

    st.subheader("Existing Appeal Rules")

    rules = get_appeal_rules(token)

    if rules is None or len(rules) == 0:
        st.info("No appeal rules found.")
        return

    for rule in rules:
        with st.expander(
            f"Denial {rule['denial_code']} → Template {rule['template_id']} (Escalation: {rule['auto_escalate']})"
        ):
            st.write(f"**Created At:** {rule['created_at']}")

            if st.button(f"Delete Rule {rule['id']}", key=f"delete_{rule['id']}"):
                if delete_appeal_rule(rule["id"], token):
                    st.success("Appeal rule deleted.")
                else:
                    st.error("Failed to delete rule.")
