import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_rules(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/rules", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_rule(rule, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/rules/save", json=rule, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_rule(rule_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/rules/{rule_id}", headers=headers)
    return r.status_code == 200

# -------------------------
# RULE EDITOR FORM
# -------------------------
def rule_form(existing_rule=None):
    st.subheader("Rule Editor")

    rule = {}

    rule["id"] = existing_rule.get("id") if existing_rule else None

    rule["name"] = st.text_input("Rule Name", value=existing_rule.get("name", "") if existing_rule else "")
    rule["category"] = st.selectbox(
        "Category",
        ["Denial", "Underpayment", "Documentation", "Payer Policy", "General"],
        index=0 if not existing_rule else ["Denial", "Underpayment", "Documentation", "Payer Policy", "General"].index(existing_rule.get("category", "General"))
    )
    rule["cdt_code"] = st.text_input("CDT Code (optional)", value=existing_rule.get("cdt_code", "") if existing_rule else "")
    rule["severity"] = st.selectbox(
        "Severity",
        ["info", "warning", "error"],
        index=0 if not existing_rule else ["info", "warning", "error"].index(existing_rule.get("severity", "info"))
    )
    rule["payer"] = st.text_input("Payer (optional)", value=existing_rule.get("payer", "") if existing_rule else "")
    rule["condition"] = st.text_area("Condition (Python expression)", value=existing_rule.get("condition", "") if existing_rule else "")
    rule["message"] = st.text_area("Message", value=existing_rule.get("message", "") if existing_rule else "")
    rule["recommendation"] = st.text_area("Recommendation", value=existing_rule.get("recommendation", "") if existing_rule else "")

    if st.button("Save Rule"):
        return rule

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def rule_editor_page(token):
    st.title("⚙️ Automation Rules Editor")

    rules = get_rules(token)

    if rules is None:
        st.error("Failed to load rules.")
        return

    st.subheader("Existing Rules")

    selected_rule = None

    for rule in rules:
        with st.expander(f"{rule.get('name')} — {rule.get('category')}"):
            st.write(f"**CDT Code:** {rule.get('cdt_code', '')}")
            st.write(f"**Severity:** {rule.get('severity', '')}")
            st.write(f"**Payer:** {rule.get('payer', '')}")
            st.write(f"**Condition:** `{rule.get('condition', '')}`")
            st.write(f"**Message:** {rule.get('message', '')}")
            st.write(f"**Recommendation:** {rule.get('recommendation', '')}")

            if st.button(f"Edit Rule {rule.get('id')}", key=f"edit_{rule.get('id')}"):
                selected_rule = rule

            if st.button(f"Delete Rule {rule.get('id')}", key=f"delete_{rule.get('id')}"):
                if delete_rule(rule.get("id"), token):
                    st.success("Rule deleted.")
                    st.rerun()
                else:
                    st.error("Failed to delete rule.")

    st.write("---")

    st.subheader("Create or Edit Rule")

    rule_to_save = rule_form(existing_rule=selected_rule)

    if rule_to_save:
        result = save_rule(rule_to_save, token)
        if result is None:
            st.error("Failed to save rule.")
        else:
            st.success("Rule saved successfully!")
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
