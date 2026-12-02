import os
import smtplib

from dotenv import load_dotenv
from email.mime.text import MIMEText

load_dotenv()


def send_email(
    to_email,
    subject,
    body
):

    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = smtp_user
    msg["To"] = to_email

    print(f"Sending email to {to_email}")

    with smtplib.SMTP(
        smtp_host,
        smtp_port
    ) as server:

        server.starttls()

        server.login(
            smtp_user,
            smtp_password
        )

        server.send_message(msg)

    print("Email sent successfully")