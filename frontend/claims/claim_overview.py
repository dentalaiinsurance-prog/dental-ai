import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_claim(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/claims/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# CLAIM HEADER UI
# -------------------------
def claim_header_ui(claim):
    st.subheader("📄 Claim Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Patient", claim.get("patient_name", "Unknown"))
        st.metric("Claim #", claim.get("claim_number", "N/A"))

    with col2:
        st.metric("Payer", claim.get("payer_name", "Unknown"))
        st.metric("DOS", claim.get("date_of_service", "N/A"))

    with col3:
        status = claim.get("status", "Unknown")
        st.metric("Status", status)

# -------------------------
# PROCEDURE TABLE UI
# -------------------------
def procedure_table_ui(claim):
    st.subheader("🦷 Procedures")

    procedures = claim.get("procedures", [])

    if not procedures:
        st.info("No procedures found for this claim.")
        return

    table_data = []
    for p in procedures:
        table_data.append({
            "Code": p.get("code", ""),
            "Description": p.get("description", ""),
            "Fee": f"${p.get('fee', 0):.2f}",
            "Allowed": f"${p.get('allowed', 0):.2f}",
            "Paid": f"${p.get('paid', 0):.2f}",
            "Violations": ", ".join(p.get("violations", [])) if p.get("violations") else "None"
        })

    st.table(table_data)

# -------------------------
# RULE VIOLATIONS PANEL UI
# -------------------------
def rule_violations_panel_ui(claim):
    st.subheader("⚠️ Rule Violations")

    violations = claim.get("rule_violations", [])

    if not violations:
        st.success("No rule violations detected.")
        return

    for v in violations:
        with st.expander(f"{v.get('type', 'Violation')} - {v.get('code', '')}"):
            st.write(f"**Code:** {v.get('code', '')}")
            st.write(f"**Type:** {v.get('type', '')}")
            st.write(f"**Message:** {v.get('message', '')}")
            st.write(f"**Payer Rule:** {v.get('payer_rule', '')}")

# -------------------------
# FINANCIAL SUMMARY UI
# -------------------------
def financial_summary_ui(claim):
    st.subheader("💰 Financial Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Charges", f"${claim.get('charges', 0):.2f}")
    col2.metric("Allowed", f"${claim.get('allowed', 0):.2f}")
    col3.metric("Paid", f"${claim.get('paid', 0):.2f}")

    balance = claim.get("balance", claim.get("charges", 0) - claim.get("paid", 0))
    col4.metric("Balance", f"${balance:.2f}")

    underpayment = claim.get("underpayment", None)
    if underpayment:
        st.warning("Underpayment Detected")
        st.write(f"**Underpaid Amount:** ${underpayment.get('amount', 0):.2f}")
        st.write(f"**Reason:** {underpayment.get('reason', 'N/A')}")

# -------------------------
# NAVIGATION BUTTONS UI
# -------------------------
def navigation_buttons_ui(claim):
    st.subheader("📍 Navigation")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📊 View Claim Timeline"):
            st.session_state["page"] = "timeline"
            st.session_state["claim"] = claim

    with col2:
        if st.button("📄 View EOB Details"):
            st.session_state["page"] = "eob_viewer"
            st.session_state["claim"] = claim

    with col3:
        if st.button("⚖️ View Rule Breakdown"):
            st.session_state["page"] = "rule_breakdown"
            st.session_state["claim"] = claim

# -------------------------
# MAIN PAGE
# -------------------------
def claim_overview_page(token):
    st.title("Claim Overview")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    claim = get_claim(claim_id, token)

    if not claim:
        st.error("Claim not found")
        return

    claim_header_ui(claim)
    procedure_table_ui(claim)
    rule_violations_panel_ui(claim)
    financial_summary_ui(claim)
    navigation_buttons_ui(claim)
