from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

def build_pdf_packet(claim, eob, era, appeal_letter, ledger):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)

    # -----------------------------
    # COVER PAGE
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 750, f"Resubmission Packet - Claim {claim.get('claim_number')}")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 720, "This packet contains all required documents for resubmission:")
    pdf.drawString(70, 700, "- Claim Summary")
    pdf.drawString(70, 680, "- EOB")
    pdf.drawString(70, 660, "- ERA")
    pdf.drawString(70, 640, "- Ledger Snapshot")
    pdf.drawString(70, 620, "- Appeal Letter (if applicable)")

    pdf.showPage()

    # -----------------------------
    # CLAIM SUMMARY
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "Claim Summary")

    pdf.setFont("Helvetica", 12)
    y = 720
    for key, value in claim.items():
        pdf.drawString(50, y, f"{key}: {value}")
        y -= 20

    pdf.showPage()

    # -----------------------------
    # EOB
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "Explanation of Benefits (EOB)")

    pdf.setFont("Helvetica", 12)
    y = 720
    for key, value in eob.items():
        pdf.drawString(50, y, f"{key}: {value}")
        y -= 20

    pdf.showPage()

    # -----------------------------
    # ERA
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "ERA 835 Payment Details")

    pdf.setFont("Helvetica", 12)
    y = 720
    for key, value in era.items():
        pdf.drawString(50, y, f"{key}: {value}")
        y -= 20

    pdf.showPage()

    # -----------------------------
    # LEDGER SNAPSHOT
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "Ledger Snapshot")

    pdf.setFont("Helvetica", 12)
    y = 720
    for key, value in ledger.items():
        pdf.drawString(50, y, f"{key}: {value}")
        y -= 20

    pdf.showPage()

    # -----------------------------
    # APPEAL LETTER
    # -----------------------------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "Appeal Letter")

    pdf.setFont("Helvetica", 12)
    y = 720

    if appeal_letter:
        for line in appeal_letter.split("\n"):
            pdf.drawString(50, y, line)
            y -= 20
            if y < 50:
                pdf.showPage()
                y = 750
    else:
        pdf.drawString(50, 720, "No appeal letter included.")

    pdf.showPage()

    pdf.save()
    buffer.seek(0)
    return buffer.getvalue()
