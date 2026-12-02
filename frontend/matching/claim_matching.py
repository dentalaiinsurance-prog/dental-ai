import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def get_matching_results(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/match", json={"claim_id": claim_id}, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MATCH CARD UI
# -------------------------
def match_card(title, color, items):
    st.markdown(
        f"""
        <div style="
            padding: 14px;
            margin-bottom: 12px;
            border-left: 6px solid {color};
            background-color: #f9f9f9;
            border-radius: 6px;
        ">
            <strong>{title}</strong>
        </div>
        """,
        unsafe_allow_html=True
    )

    if not items:
        st.write("No items found.")
        return

    for item in items:
        with st.expander(f"{item.get('code', '')} — {item.get('description', '')}"):
            st.write(f"**Code:** {item.get('code', '')}")
            st.write(f"**Description:** {item.get('description', '')}")
            st.write(f"**Claim Fee:** ${item.get('claim_fee', 0)}")
            st.write(f"**EOB Allowed:** ${item.get('eob_allowed', 0)}")
            st.write(f"**EOB Paid:** ${item.get('eob_paid', 0)}")
            st.write(f"**Status:** {item.get('status', '')}")

            if "reason" in item:
                st.write(f"**Reason:** {item.get('reason', '')}")

# -------------------------
# MAIN PAGE
# -------------------------
def claim_matching_page(token):
    st.title("🔗 Claim Matching")

    # If user clicked from Claim Overview
    if "claim" in st.session_state:
        claim_id = st.session_state["claim"].get("id", "")
    else:
        claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    results = get_matching_results(claim_id, token)

    if results is None:
        st.error("Matching results not found.")
        return

    # Matched lines
    match_card("Matched Lines", "#4A90E2", results.get("matched", []))

    # Underpaid lines
    match_card("Underpaid Lines", "#F5A623", results.get("underpaid", []))

    # Overpaid lines
    match_card("Overpaid Lines", "#7ED321", results.get("overpaid", []))

    # Missing from EOB
    match_card("Missing From EOB", "#D0021B", results.get("missing_from_eob", []))

    # Missing from Claim
    match_card("Missing From Claim", "#9013FE", results.get("missing_from_claim", []))

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "claim_overview"
