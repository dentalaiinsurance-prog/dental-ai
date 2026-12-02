import pymupdf  # replaces deprecated "fitz"
import pytesseract
from PIL import Image
import io


def extract_text(file_bytes: bytes) -> str:
    """
    Extract text from PDF or image bytes.
    Works with:
      - PDF files (multi-page)
      - PNG/JPG/TIFF images
    """

    try:
        # Try opening as PDF first
        pdf = pymupdf.open(stream=file_bytes, filetype="pdf")
        text = []

        for page in pdf:
            text.append(page.get_text("text"))

        pdf.close()
        return "\n".join(text).strip()

    except Exception:
        # Not a PDF → try image OCR
        try:
            image = Image.open(io.BytesIO(file_bytes))
            extracted = pytesseract.image_to_string(image)
            return extracted.strip()

        except Exception as e:
            return f"OCR_ERROR: {str(e)}"
