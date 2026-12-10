import pytesseract
from pdf2image import convert_from_bytes
import numpy as np
import cv2

from PIL import Image
from io import BytesIO


POPPLER_PATH = r"C:\Users\roman\Downloads\poppler\poppler-26.09.0\Library\bin"


def extract_text_from_pdf(pdf_bytes: bytes):

    try:

        pages = convert_from_bytes(
            pdf_bytes,
            poppler_path=POPPLER_PATH,
            dpi=150,
            first_page=1,
            last_page=3
        )

        full_text = []

        for page in pages:

            image = cv2.cvtColor(
                np.array(page),
                cv2.COLOR_RGB2GRAY
            )

            text = pytesseract.image_to_string(
                image,
                config="--psm 6"
            )

            full_text.append(text)

        return "\n\n".join(full_text)

    except Exception as e:

        return f"OCR_ERROR: {str(e)}"


def extract_text_from_image(image_bytes: bytes):

    try:

        image = Image.open(
            BytesIO(image_bytes)
        )

        image = cv2.cvtColor(
            np.array(image),
            cv2.COLOR_RGB2GRAY
        )

        text = pytesseract.image_to_string(
            image,
            config="--psm 6"
        )

        return text

    except Exception as e:

        return f"OCR_ERROR: {str(e)}"