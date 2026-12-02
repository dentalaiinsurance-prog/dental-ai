import streamlit as st
import pandas as pd

from api import (
    get_claim_workspace,
    get_claim_history,
    get_claim_status,
    extract_eob,
    get_era_dashboard,
    get_underpayment_details,
    predict_denial,
    run_claim_audit,
    analyze_carrier,
    get_contracts,
    compare_claims,
    generate_appeal_packet,
    get_claim_attachments,
    add_claim_attachment
)

def render():
    st.title("🧾 Unified Claim Workspace")

    claim_id = st.text_input("Enter Claim ID")

    if st.button("Load Claim Workspace"):
        if not claim_id:
            st.error("Claim ID required.")
            return

        with st.spinner("Loading claim workspace..."):
            data = get_claim_workspace(claim_id)

        if "error" in data:
            st.error(data["error"])
            return

        # -------------------------
        # Claim Overview
        # -------------------------
        st.subheader("Claim Overview")
        st.json(data.get("overview", {}))

        # -------------------------
        # Procedures
        # -------------------------
        st.subheader("Procedures")
        proc_df = pd.DataFrame(data.get("procedures", []))
        st.dataframe(proc_df, use_container_width=True)

        # -------------------------
        # Claim Timeline
        # -------------------------
        st.subheader("Claim Timeline")
        timeline = get_claim_history(claim_id)
        st.json(timeline)

        # -------------------------
        # Real-Time Status
        # -------------------------
        st.subheader("Real-Time Status")
        status = get_claim_status(claim_id)
        st.json(status)

        # -------------------------
        # EOB Extraction
        # -------------------------
        st.subheader("EOB Extraction")
        if st.button("Extract EOB"):
            with st.spinner("Extracting EOB..."):
                eob = extract_eob(data.get("raw_eob_text", ""))
            st.json(eob)

        # -------------------------
        # ERA Posting
        # -------------------------
        st.subheader("ERA Posting")
        era_data = data.get("era", {})
        st.json(era_data)

        # -------------------------
        # Underpayment Detection
        # -------------------------
        st.subheader("Underpayment Analysis")
        underpay = get_underpayment_details(claim_id)
        st.json(underpay)

        # -------------------------
        # Denial Prediction
        # -------------------------
        st.subheader("Denial Prediction")
        if st.button("Run Denial Prediction"):
            payload = {
                "claim_id": claim_id,
                "procedures": data.get("procedures", [])
            }
            with st.spinner("Predicting denial..."):
                denial = predict_denial(payload)
            st.json(denial)

        # -------------------------
        # Appeal Packet
        # -------------------------
        st.subheader("Appeal Packet")
        if st.button("Generate Appeal Packet"):
            payload = {"claim_id": claim_id}
            with st.spinner("Generating appeal packet..."):
                appeal = generate_appeal_packet(payload)
            st.json(appeal)

        # -------------------------
        # Audit Report
        # -------------------------
        st.subheader("Audit Report")
        if st.button("Run Audit"):
            with st.spinner("Running audit..."):
                audit = run_claim_audit(claim_id)
            st.json(audit)

        # -------------------------
        # Payer Analytics
        # -------------------------
        st.subheader("Payer Analytics")
        payer_name = data.get("overview", {}).get("payer", "")
        if payer_name:
            analytics = analyze_carrier(payer_name)
            st.json(analytics)
        else:
            st.info("No payer name found for analytics.")

        # -------------------------
        # Contract Comparison
        # -------------------------
        st.subheader("Contract Comparison")
        contracts = get_contracts()
        st.json(contracts)

        # -------------------------
        # Claim Attachments
        # -------------------------
        st.subheader("Attachments")

        attach_df = pd.DataFrame(get_claim_attachments(claim_id).get("attachments", []))
        st.dataframe(attach_df, use_container_width=True)

        uploaded_file = st.file_uploader("Add Attachment", type=["pdf", "png", "jpg", "jpeg"])
        if uploaded_file and st.button("Upload Attachment"):
            with st.spinner("Uploading..."):
                result = add_claim_attachment(claim_id, uploaded_file)
            st.json(result)
