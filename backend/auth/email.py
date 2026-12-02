import uuid

# ============================
# TOKEN GENERATION
# ============================

def generate_token() -> str:
    """
    Generate a unique token for email verification or password reset.
    """
    return str(uuid.uuid4())


# ============================
# EMAIL SENDER (DEV PLACEHOLDER)
# ============================

def send_email(to: str, subject: str, body: str):
    """
    Placeholder email sender.
    In production, replace with SMTP, SendGrid, Mailgun, etc.
    """
    print("====================================")
    print(f"EMAIL TO: {to}")
    print(f"SUBJECT: {subject}")
    print("BODY:")
    print(body)
    print("====================================")


# ============================
# VERIFICATION EMAIL BUILDER
# ============================

def send_verification_email(email: str, token: str):
    """
    Build and send the email verification message.
    """
    subject = "Verify Your Dental AI Account"
    body = (
        f"Welcome!\n\n"
        f"Please verify your account by using this token:\n\n"
        f"{token}\n\n"
        f"If you did not create an account, you can ignore this message."
    )

    send_email(email, subject, body)


# ============================
# PASSWORD RESET EMAIL BUILDER
# ============================

def send_password_reset_email(email: str, token: str):
    """
    Build and send the password reset message.
    """
    subject = "Reset Your Dental AI Account Password"
    body = (
        f"We received a request to reset your password.\n\n"
        f"Use this token to reset your password:\n\n"
        f"{token}\n\n"
        f"If you did not request a password reset, you can ignore this message."
    )

    send_email(email, subject, body)
