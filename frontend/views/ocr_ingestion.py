import streamlit as st
from api import ocr_ingest

def render():
    st.title("🖹 Document OCR & Ingestion")

    st.write("Upload scanned PDFs, images, or faxes. The system will extract text, classify the document, and route it automatically.")

    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["pdf", "png", "jpg", "jpeg", "tiff"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.info(f"{len(uploaded_files)} files selected.")

    if uploaded_files and st.button("Run OCR"):
        with st.spinner("Processing documents..."):
            result = ocr_ingest(uploaded_files)

        if "error" in result:
            st.error(result["error"])
            return

        st.success("OCR completed!")

        docs = result.get("documents", [])

        for doc in docs:
            st.markdown(
                f"""
                <div style="
                    padding: 14px;
                    margin-bottom: 12px;
                    border-left: 6px solid #5DADE2;
                    background-color: #EBF5FB;
                    border-radius: 6px;
                ">
                    <strong>File:</strong> {doc.get('filename')}<br>
                    <strong>Type:</strong> {doc.get('classification')}<br>
                    <strong>Confidence:</strong> {doc.get('confidence')}<br>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.subheader("Extracted Text")
            st.code(doc.get("text", "No text extracted."))
