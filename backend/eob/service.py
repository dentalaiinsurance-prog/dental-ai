import io
import fitz  # PyMuPDF

from backend.eob.parser import parse_eob_data


# ============================
# EXTRACT TEXT FROM PDF
# ============================
def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""

    for page in doc:
        text += page.get_text()

    return text
