import streamlit as st
from api import run_claim_audit

def render():
    st.title("📝 Claim Audit Report")

    claim_id = st.text_input("Claim ID")

    if st.button("Generate Audit Report"):
        if not claim_id:
            st.error("Claim ID required.")
            return

        with st.spinner("Running full audit pipeline..."):
            data = run_claim_audit(claim_id)

        if not data:
            st.error("Audit failed or claim not found.")
            return

        # -------------------------
        # Audit Summary
        # -------------------------
        st.subheader("Audit Summary")

        st.markdown(
            f"""
            <div style="
                padding: 14px;
                margin-bottom: 12px;
                border-left: 6px solid #2E86C1;
                background-color: #EBF5FB;
                border-radius: 6px;
            ">
                <strong>Claim ID:</strong> {claim_id}<br>
                <strong>Status:</strong> Completed
            </div>
            """,
            unsafe_allow_html=True
        )

        # -------------------------
        # Claim Details
        # -------------------------
        st.subheader("Claim Details")
        st.json(data.get("claim", {}))

        # -------------------------
        # EOB Details
        # -------------------------
        st.subheader("EOB Details")
        st.json(data.get("eob", {}))

        # -------------------------
        # Rule Violations
        # -------------------------
        st.subheader("Rule Violations")
        violations = data.get("rule_violations", [])
        if violations:
            for v in violations:
                st.error(v)
        else:
            st.success("No rule violations detected.")

        # -------------------------
        # Underpayment Analysis
        # -------------------------
        st.subheader("Underpayment Analysis")
        st.json(data.get("underpayment", {}))

        # -------------------------
        # Appeal Letter
        # -------------------------
        st.subheader("Appeal Letter")
        st.code(data.get("appeal", "No appeal letter generated."))

        # -------------------------
        # Carrier Analysis
        # -------------------------
        st.subheader("Carrier Analysis")
        st.json(data.get("carrier_analysis", {}))

        # -------------------------
        # Timeline
        # -------------------------
        st.subheader("Claim Timeline")
        st.json(data.get("timeline", {}))
