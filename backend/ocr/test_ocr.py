from pathlib import Path
from backend.ocr.extract import extract_text_from_pdf

pdf_path = Path("insu.pdf")

with open(pdf_path, "rb") as f:
    pdf_bytes = f.read()

result = extract_text_from_pdf(pdf_bytes)

print(result[:1000])
`