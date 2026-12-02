from fastapi import APIRouter
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO
import base64

router = APIRouter(
    prefix="/pdf",
    tags=["PDF Export"]
)


@router.post("/claim-report")
def claim_report(payload: dict):

    claim_id = payload.get("claim_id", "UNKNOWN")
    patient_name = payload.get("patient_name", "Unknown")
    carrier_id = payload.get("carrier_id", "Unknown")

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=letter
    )

    pdf.drawString(50, 750, "Dental AI Claim Report")
    pdf.drawString(50, 720, f"Claim ID: {claim_id}")
    pdf.drawString(50, 700, f"Patient: {patient_name}")
    pdf.drawString(50, 680, f"Carrier: {carrier_id}")

    pdf.save()

    pdf_bytes = buffer.getvalue()

    return {
        "file_name": f"{claim_id}_report.pdf",
        "pdf": base64.b64encode(pdf_bytes).decode()
    }


@router.post("/executive-report")
def executive_report(payload: dict):

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=letter
    )

    pdf.drawString(50, 750, "Dental AI Executive Report")
    pdf.drawString(
        50,
        720,
        f"Total Claims: {payload.get('total_claims', 0)}"
    )

    pdf.save()

    pdf_bytes = buffer.getvalue()

    return {
        "file_name": "executive_report.pdf",
        "pdf": base64.b64encode(pdf_bytes).decode()
    }


@router.post("/clinic-report")
def clinic_report(payload: dict):

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=letter
    )

    pdf.drawString(50, 750, "Dental AI Clinic Report")
    pdf.drawString(
        50,
        720,
        f"Clinic: {payload.get('name', 'Unknown Clinic')}"
    )

    pdf.save()

    pdf_bytes = buffer.getvalue()

    return {
        "file_name": "clinic_report.pdf",
        "pdf": base64.b64encode(pdf_bytes).decode()
    }


@router.get("/health")
def health():

    return {
        "status": "healthy"
    }