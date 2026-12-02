import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_denied_claims(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/followup/denied", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def generate_appeal(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/appeals/generate/{claim_id}", headers=headers)
    return r.status_code == 200, r.json() if r.status_code == 200 else None


def save_appeal(payload, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/appeals/save", headers=headers, json=payload)
    return r.status_code == 200


def get_appeal_history(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/appeals/history/{claim_id}", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def appeal_letter_generator_page(token):
    st.title("✉️ Appeal Letter Generator")

    # -------------------------
    # Select Denied Claim
    # -------------------------
    st.subheader("Denied Claims")

    denied = get_denied_claims(token)

    if denied is None or len(denied) == 0:
        st.info("No denied claims found.")
        return

    claim_id = st.selectbox(
        "Select Claim",
        [d["claim_id"] for d in denied]
    )

    if not claim_id:
        return

    st.write("---")

    # -------------------------
    # Generate Appeal Letter
    # -------------------------
    st.subheader("Generate Appeal Letter")

    if st.button("Generate Appeal"):
        ok, result = generate_appeal(claim_id, token)
        if ok:
            st.success("Appeal letter generated.")
            st.session_state["appeal_text"] = result["letter"]
        else:
            st.error("Failed to generate appeal letter.")

    # Show generated letter
    appeal_text = st.session_state.get("appeal_text", "")

    if appeal_text:
        st.write("### Appeal Letter")
        edited_text = st.text_area("Edit Appeal Letter", appeal_text, height=300)

        # -------------------------
        # Save Appeal
        # -------------------------
        if st.button("Save Appeal"):
            payload = {
                "claim_id": claim_id,
                "letter": edited_text
            }
            if save_appeal(payload, token):
                st.success("Appeal saved to claim timeline.")
            else:
                st.error("Failed to save appeal.")

    st.write("---")

    # -------------------------
    # Appeal History
    # -------------------------
    st.subheader("📘 Appeal History")

    history = get_appeal_history(claim_id, token)

    if history is None or len(history) == 0:
        st.info("No previous appeals.")
    else:
        for h in history:
            with st.expander(f"{h['timestamp']} — {h['status']}"):
                st.write(f"**Status:** {h['status']}")
                st.write(f"**Letter:**")
                st.text_area("", h["letter"], height=200)
