from fastapi import APIRouter
from fastapi.responses import JSONResponse

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

import tempfile
import base64
import os

router = APIRouter(
    prefix="/pdf",
    tags=["PDF"]
)


def create_pdf(lines, filename):

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    pdf = canvas.Canvas(
        temp_file.name,
        pagesize=letter
    )

    y = 750

    for line in lines:

        pdf.drawString(
            50,
            y,
            str(line)
        )

        y -= 20

        if y < 50:
            pdf.showPage()
            y = 750

    pdf.save()

    with open(temp_file.name, "rb") as f:
        encoded = base64.b64encode(
            f.read()
        ).decode()

    os.unlink(temp_file.name)

    return {
        "file_name": filename,
        "pdf": encoded
    }


@router.post("/executive-report")
def executive_report(data: dict):

    lines = [
        "Executive Report",
        "",
    ]

    for key, value in data.items():
        lines.append(
            f"{key}: {value}"
        )

    return create_pdf(
        lines,
        "executive_report.pdf"
    )


@router.post("/claim-report")
def claim_report(data: dict):

    lines = [
        "Claim Report",
        "",
    ]

    for key, value in data.items():
        lines.append(
            f"{key}: {value}"
        )

    return create_pdf(
        lines,
        "claim_report.pdf"
    )