import streamlit as st
from api import generate_appeal_packet

def render():
    st.title("📂 Appeal Packet Generator")

    st.write("Generate a full appeal packet for a denied or underpaid claim.")

    claim_id = st.text_input("Claim ID", "12345")
    payer = st.text_input("Payer Name", "Delta Dental")
    patient_name = st.text_input("Patient Name", "John Doe")
    denial_reason = st.text_area("Denial / Underpayment Reason")
    clinical_notes = st.text_area("Clinical Notes / Justification")
    attachments = st.text_area("Attachments (e.g., X-rays, perio chart, narratives)")

    if st.button("Generate Appeal Packet"):
        if not claim_id or not payer or not patient_name:
            st.error("Claim ID, Payer, and Patient Name are required.")
            return

        payload = {
            "claim_id": claim_id,
            "payer": payer,
            "patient_name": patient_name,
            "denial_reason": denial_reason,
            "clinical_notes": clinical_notes,
            "attachments": attachments,
        }

        result = generate_appeal_packet(payload)

        if "error" in result:
            st.error(result["error"])
            return

        st.subheader("Appeal Packet Summary")

        st.markdown(
            f"""
            <div style="
                padding: 14px;
                margin-bottom: 12px;
                border-left: 6px solid #34495E;
                background-color: #ECF0F1;
                border-radius: 6px;
            ">
                <strong>Claim ID:</strong> {result.get('claim_id', claim_id)}<br>
                <strong>Payer:</strong> {result.get('payer', payer)}<br>
                <strong>Patient:</strong> {result.get('patient_name', patient_name)}<br>
                <strong>Status:</strong> {result.get('status', 'Generated')}<br>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.subheader("Appeal Letter")
        st.code(result.get("appeal_letter", "No letter returned."))

        st.subheader("Included Documents")
        docs = result.get("documents", [])
        if docs:
            for d in docs:
                st.markdown(f"- **{d.get('type', 'Document')}**: {d.get('description', '')}")
        else:
            st.info("No document list returned.")
