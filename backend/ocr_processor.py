import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import tempfile


def process_pdf(pdf_path: str) -> str:
    """
    Extract text from a PDF using Tesseract OCR.
    """

    text_chunks = []

    with tempfile.TemporaryDirectory() as tmpdir:

        images = convert_from_path(
            pdf_path,
            output_folder=tmpdir,
            poppler_path=r"C:\Users\roman\Downloads\poppler\poppler-26.09.0\Library\bin"
        )

        for img in images:

            if img.mode != "RGB":
                img = img.convert("RGB")

            text = pytesseract.image_to_string(img)

            text_chunks.append(text)

    return "\n".join(text_chunks)