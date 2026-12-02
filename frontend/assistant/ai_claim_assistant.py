import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# -------------------------
# API CALL
# -------------------------
def ask_ai(question, claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"question": question, "claim_id": claim_id}
    r = requests.post(f"{API_BASE}/assistant/ask", json=payload, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

# -------------------------
# MAIN PAGE
# -------------------------
def ai_claim_assistant_page(token):
    st.title("🤖 AI Claim Assistant")

    # Claim context
    if "claim" in st.session_state:
        claim_id = st.session_state["claim"].get("id", "")
        st.info(f"Working with Claim ID: {claim_id}")
    else:
        claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    st.subheader("Ask a Question About This Claim")

    question = st.text_area("Your Question")

    if st.button("Ask AI"):
        if not question.strip():
            st.error("Please enter a question.")
            return

        with st.spinner("AI is analyzing the claim..."):
            response = ask_ai(question, claim_id, token)

        if response is None:
            st.error("AI request failed.")
            return

        st.subheader("AI Response")
        st.write(response.get("answer", "No answer returned."))

        # Suggested follow-ups
        followups = response.get("followups", [])
        if followups:
            st.subheader("Suggested Follow-Up Questions")
            for f in followups:
                if st.button(f):
                    st.session_state["assistant_question"] = f
                    st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
