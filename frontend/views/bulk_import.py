import streamlit as st
from api import bulk_import_claims

def render():
    st.title("📥 Bulk Claim Import")

    st.write("Upload multiple claim PDFs to import them into the system.")

    uploaded_files = st.file_uploader(
        "Select claim PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.info(f"{len(uploaded_files)} files selected.")

    if uploaded_files and st.button("Import Claims"):
        with st.spinner("Importing claims..."):
            result = bulk_import_claims(uploaded_files)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("Bulk import complete!")

        imported = result.get("imported", [])
        failed = result.get("failed", [])

        # -------------------------
        # Imported Claims
        # -------------------------
        st.subheader("Imported Claims")

        if imported:
            for claim in imported:
                claim_id = claim.get("claim_id", "Unknown")
                status = claim.get("status", "Imported")

                st.markdown(
                    f"""
                    <div style="
                        padding: 12px;
                        margin-bottom: 10px;
                        border-left: 6px solid #27AE60;
                        background-color: #E9F7EF;
                        border-radius: 6px;
                    ">
                        <strong>Claim ID:</strong> {claim_id}<br>
                        <strong>Status:</strong> {status}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.info("No claims imported.")

        # -------------------------
        # Failed Claims
        # -------------------------
        st.subheader("Failed Imports")

        if failed:
            for fail in failed:
                filename = fail.get("file", "Unknown")
                reason = fail.get("reason", "Unknown")

                st.markdown(
                    f"""
                    <div style="
                        padding: 12px;
                        margin-bottom: 10px;
                        border-left: 6px solid #C0392B;
                        background-color: #FDEDEC;
                        border-radius: 6px;
                    ">
                        <strong>File:</strong> {filename}<br>
                        <strong>Reason:</strong> {reason}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.info("No failed imports.")
