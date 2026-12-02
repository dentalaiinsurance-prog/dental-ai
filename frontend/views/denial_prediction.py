import streamlit as st
from api import predict_denial

def render():
    st.title("🧠 Denial Prediction")

    st.write("Use the ML model to predict whether a claim will be denied.")

    # -------------------------
    # Claim Inputs
    # -------------------------
    claim_id = st.text_input("Claim ID", "12345")
    procedures = st.text_input("Procedures (comma-separated)", "D1110, D2740")
    amount = st.number_input("Claim Amount", min_value=0.0, value=150.00)
    patient_age = st.number_input("Patient Age", min_value=1, value=35)
    payer = st.text_input("Payer Name", "Delta Dental")

    if st.button("Predict Denial"):
        proc_list = [p.strip() for p in procedures.split(",")]

        payload = {
            "claim_id": claim_id,
            "procedures": proc_list,
            "amount": amount,
            "patient_age": patient_age,
            "payer": payer
        }

        result = predict_denial(payload)

        # -------------------------
        # Display Results
        # -------------------------
        st.subheader("Prediction Result")

        probability = result.get("denial_probability", None)
        factors = result.get("top_factors", [])

        if probability is None:
            st.error("Prediction failed or backend error.")
            return

        # Probability card
        st.markdown(
            f"""
            <div style="
                padding: 14px;
                margin-bottom: 12px;
                border-left: 6px solid #C0392B;
                background-color: #FDEDEC;
                border-radius: 6px;
            ">
                <strong>Denial Probability:</strong> {probability * 100:.2f}%
            </div>
            """,
            unsafe_allow_html=True
        )

        # Factors
        st.subheader("Top Contributing Factors")

        if not factors:
            st.info("No factors returned.")
        else:
            for f in factors:
                st.markdown(
                    f"""
                    <div style="
                        padding: 10px;
                        margin-bottom: 8px;
                        border-left: 6px solid #8E44AD;
                        background-color: #F5EEF8;
                        border-radius: 6px;
                    ">
                        <strong>{f['feature']}:</strong> {f['impact']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
