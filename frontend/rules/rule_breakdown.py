import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_rule_breakdown(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/rules/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# RULE CARD UI
# -------------------------
def rule_card(rule):
    code = rule.get("code", "")
    category = rule.get("category", "Unknown")
    message = rule.get("message", "")
    payer_rule = rule.get("payer_rule", "")
    severity = rule.get("severity", "info")
    recommendation = rule.get("recommendation", "No recommendation provided.")

    color_map = {
        "info": "#4A90E2",
        "warning": "#F5A623",
        "error": "#D0021B"
    }

    border_color = color_map.get(severity, "#4A90E2")

    st.markdown(
        f"""
        <div style="
            padding: 14px;
            margin-bottom: 12px;
            border-left: 6px solid {border_color};
            background-color: #f9f9f9;
            border-radius: 6px;
        ">
            <strong>CDT Code:</strong> {code}<br>
            <strong>Category:</strong> {category}<br>
            <strong>Message:</strong> {message}<br><br>
            <strong>Payer Rule:</strong><br>
            <div style="margin-left: 10px; font-size: 14px;">{payer_rule}</div><br>
            <strong>Recommendation:</strong><br>
            <div style="margin-left: 10px; font-size: 14px;">{recommendation}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# -------------------------
# MAIN PAGE
# -------------------------
def rule_breakdown_page(token):
    st.title("⚖️ Rule Breakdown")

    # If user clicked from Claim Overview
    if "claim" in st.session_state:
        claim_id = st.session_state["claim"].get("id", "")
    else:
        claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    rules = get_rule_breakdown(claim_id, token)

    if rules is None:
        st.error("No rule breakdown found for this claim.")
        return

    if len(rules) == 0:
        st.success("No rule violations detected for this claim.")
        return

    st.subheader("Triggered Rules")

    for rule in rules:
        rule_card(rule)

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "claim_overview"
