import streamlit as st
from api import extract_eob

def render():
    st.title("📄 EOB Viewer")

    st.write("Upload an EOB PDF or paste raw text to extract details.")

    # -----------------------------
    # PDF Upload
    # -----------------------------
    uploaded_file = st.file_uploader("Upload EOB PDF", type=["pdf"])

    raw_text = st.text_area("Or paste EOB text manually")

    if st.button("Extract EOB"):
        if uploaded_file:
            # Read PDF bytes
            pdf_bytes = uploaded_file.read()

            # Convert bytes to text (placeholder)
            # Later we will replace this with real OCR
            text = pdf_bytes.decode("latin-1", errors="ignore")
        elif raw_text.strip():
            text = raw_text
        else:
            st.error("Please upload a PDF or enter text.")
            return

        # -----------------------------
        # Call backend
        # -----------------------------
        result = extract_eob(text)

        # -----------------------------
        # Display results
        # -----------------------------
        st.subheader("Extracted EOB Data")
        st.json(result)
