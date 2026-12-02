import streamlit as st
from api import get_automation_queue, run_automation

def render():
    st.title("🚀 Automation Queue")

    st.write("Monitor and run automated claim processing.")

    # -------------------------
    # Load Queue
    # -------------------------
    queue = get_automation_queue()

    if not queue:
        st.info("No claims in the automation queue.")
        return

    claim_ids = [item["claim_id"] for item in queue]

    selected_claim = st.selectbox("Select Claim", claim_ids)

    if not selected_claim:
        return

    # -------------------------
    # Display Claim Info
    # -------------------------
    claim_info = next((item for item in queue if item["claim_id"] == selected_claim), None)

    if claim_info:
        st.subheader("Claim Overview")

        st.markdown(
            f"""
            <div style="
                padding: 14px;
                margin-bottom: 12px;
                border-left: 6px solid #27AE60;
                background-color: #E9F7EF;
                border-radius: 6px;
            ">
                <strong>Claim ID:</strong> {claim_info['claim_id']}<br>
                <strong>Status:</strong> {claim_info['status']}<br>
                <strong>Patient:</strong> {claim_info['patient_name']}<br>
                <strong>Payer:</strong> {claim_info['payer_name']}<br>
                <strong>Amount:</strong> ${claim_info['amount']}
            </div>
            """,
            unsafe_allow_html=True
        )

    # -------------------------
    # Run Automation
    # -------------------------
    st.subheader("Run Automation")

    if st.button("Run Full Automation Pipeline"):
        result = run_automation(selected_claim)

        st.subheader("Automation Result")
        st.json(result)
