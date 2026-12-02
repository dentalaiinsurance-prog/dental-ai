from fastapi import APIRouter, UploadFile, File
import pdfplumber
import pytesseract
from PIL import Image
import re
import uuid
import os

router = APIRouter()

EOB_UPLOAD_FOLDER = "eob_uploads"
os.makedirs(EOB_UPLOAD_FOLDER, exist_ok=True)

@router.post("/extract")
async def extract_eob(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    extension = file.filename.split(".")[-1]
    save_path = f"{EOB_UPLOAD_FOLDER}/{file_id}.{extension}"

    with open(save_path, "wb") as f:
        f.write(await file.read())

    # Extract text from PDF or scanned image
    text = ""
    try:
        with pdfplumber.open(save_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except:
        image = Image.open(save_path)
        text = pytesseract.image_to_string(image)

    text = re.sub(r"\s+", " ", text)

    # --- Extract key fields ---
    payer = re.search(r"Payer[: ]+(.*?) ", text)
    patient = re.search(r"Patient[: ]+(.*?) ", text)
    subscriber_id = re.search(r"(Subscriber ID|Member ID)[: ]+(\S+)", text)
    claim_number = re.search(r"Claim Number[: ]+(\S+)", text)
    dos = re.search(r"(Date of Service|DOS)[: ]+(\S+)", text)

    # --- Extract financial fields ---
    allowed = re.search(r"Allowed Amount[: ]+(\d+\.\d{2})", text)
    paid = re.search(r"(Paid Amount|Payment)[: ]+(\d+\.\d{2})", text)
    patient_resp = re.search(r"(Patient Responsibility|PR)[: ]+(\d+\.\d{2})", text)

    # --- Extract adjustment codes ---
    adjustments = re.findall(r"(CO|PR|OA|PI)-(\d+)", text)

    # --- Extract CDT procedures ---
    procedure_matches = re.findall(r"(D\d{4}).*?(\d+\.\d{2})", text)
    procedures = [{"cdt_code": code, "amount": float(amount)} for code, amount in procedure_matches]

    return {
        "file_id": file_id,
        "file_path": save_path,
        "payer": payer.group(1) if payer else None,
        "patient": patient.group(1) if patient else None,
        "subscriber_id": subscriber_id.group(2) if subscriber_id else None,
        "claim_number": claim_number.group(1) if claim_number else None,
        "date_of_service": dos.group(2) if dos else None,
        "allowed_amount": float(allowed.group(1)) if allowed else None,
        "paid_amount": float(paid.group(2)) if paid else None,
        "patient_responsibility": float(patient_resp.group(2)) if patient_resp else None,
        "adjustments": [{"group": g, "code": c} for g, c in adjustments],
        "procedures": procedures,
        "raw_text_preview": text[:500]
    }
