import streamlit as st
import pandas as pd
from api import compare_claims

def render():
    st.title("⚖️ Claim Comparison")

    st.write("Compare two claims side-by-side to identify differences in fees, allowed amounts, payments, denial reasons, and timelines.")

    col1, col2 = st.columns(2)

    with col1:
        claim_id_1 = st.text_input("Claim ID #1")

    with col2:
        claim_id_2 = st.text_input("Claim ID #2")

    if st.button("Compare Claims"):
        if not claim_id_1 or not claim_id_2:
            st.error("Both claim IDs are required.")
            return

        with st.spinner("Comparing claims..."):
            result = compare_claims(claim_id_1, claim_id_2)

        if "error" in result:
            st.error(result["error"])
            return

        claim1 = result.get("claim_1", {})
        claim2 = result.get("claim_2", {})

        # -------------------------
        # Claim Overview
        # -------------------------
        st.subheader("Claim Overview")

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1")
            st.json(claim1.get("overview", {}))

        with colB:
            st.markdown("### Claim 2")
            st.json(claim2.get("overview", {}))

        # -------------------------
        # Procedures Comparison
        # -------------------------
        st.subheader("Procedures")

        proc1 = pd.DataFrame(claim1.get("procedures", []))
        proc2 = pd.DataFrame(claim2.get("procedures", []))

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1 Procedures")
            st.dataframe(proc1, use_container_width=True)

        with colB:
            st.markdown("### Claim 2 Procedures")
            st.dataframe(proc2, use_container_width=True)

        # -------------------------
        # Financial Comparison
        # -------------------------
        st.subheader("Financial Comparison")

        fin1 = claim1.get("financials", {})
        fin2 = claim2.get("financials", {})

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1")
            st.json(fin1)

        with colB:
            st.markdown("### Claim 2")
            st.json(fin2)

        # -------------------------
        # Denial Reasons
        # -------------------------
        st.subheader("Denial Reasons")

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1")
            for reason in claim1.get("denial_reasons", []):
                st.error(reason)

        with colB:
            st.markdown("### Claim 2")
            for reason in claim2.get("denial_reasons", []):
                st.error(reason)

        # -------------------------
        # Underpayment Comparison
        # -------------------------
        st.subheader("Underpayment Analysis")

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1")
            st.json(claim1.get("underpayment", {}))

        with colB:
            st.markdown("### Claim 2")
            st.json(claim2.get("underpayment", {}))

        # -------------------------
        # Timeline Comparison
        # -------------------------
        st.subheader("Timeline Comparison")

        colA, colB = st.columns(2)

        with colA:
            st.markdown("### Claim 1 Timeline")
            st.json(claim1.get("timeline", {}))

        with colB:
            st.markdown("### Claim 2 Timeline")
            st.json(claim2.get("timeline", {}))
