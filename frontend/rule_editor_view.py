import streamlit as st
import json

RULES_FILE = "rules.json"

def load_rules():
    """Load rules from local JSON file."""
    try:
        with open(RULES_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        st.error("Error reading rules.json — file may be corrupted.")
        return []

def save_rules(rules):
    """Save rules back to JSON file."""
    with open(RULES_FILE, "w") as f:
        json.dump(rules, f, indent=4)

def show_rule_editor_view():
    """Main Streamlit view for rule editing."""
    st.title("Rule Editor")
    st.info("Admins can add, edit, or delete rules here.")

    rules = load_rules()

    # -------------------------
    # Display existing rules
    # -------------------------
    st.subheader("Existing Rules")

    if not rules:
        st.warning("No rules found.")
    else:
        for idx, rule in enumerate(rules):
            st.markdown(f"### Rule {idx + 1}")
            st.write(f"**Name:** {rule.get('name', '')}")
            st.write(f"**Condition:** `{rule.get('condition', '')}`")
            st.write(f"**Action:** `{rule.get('action', '')}`")

            if st.button(f"Delete Rule {idx + 1}"):
                rules.pop(idx)
                save_rules(rules)
                st.success("Rule deleted.")
                st.experimental_rerun()

    # -------------------------
    # Add new rule
    # -------------------------
    st.subheader("Add New Rule")

    new_name = st.text_input("Rule Name")
    new_condition = st.text_area("Condition (Python expression)")
    new_action = st.text_area("Action (Python code)")

    if st.button("Add Rule"):
        if not new_name or not new_condition or not new_action:
            st.error("All fields are required.")
        else:
            new_rule = {
                "name": new_name,
                "condition": new_condition,
                "action": new_action
            }
            rules.append(new_rule)
            save_rules(rules)
            st.success("Rule added successfully!")
            st.experimental_rerun()
