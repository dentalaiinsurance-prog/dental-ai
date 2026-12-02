import smtplib
from email.message import EmailMessage

def send_packet_email(pdf_bytes, claim_number, to_address):
    msg = EmailMessage()
    msg["Subject"] = f"Resubmission Packet - Claim {claim_number}"
    msg["From"] = "noreply@yourdomain.com"
    msg["To"] = to_address

    msg.set_content(
        f"""
        Attached is the resubmission packet for claim {claim_number}.
        Please review and process accordingly.
        """
    )

    msg.add_attachment(
        pdf_bytes,
        maintype="application",
        subtype="pdf",
        filename=f"packet_{claim_number}.pdf"
    )

    try:
        with smtplib.SMTP("localhost") as server:
            server.send_message(msg)
        return {"status": "sent", "method": "email"}
    except Exception as e:
        return {"status": "error", "details": str(e)}
