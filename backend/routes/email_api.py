from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.email_service import (
    send_email
)

router = APIRouter(
    prefix="/email",
    tags=["Email"]
)


class EmailRequest(BaseModel):

    to_email: str

    subject: str

    body: str


@router.post("/send")
def send_test_email(
    request: EmailRequest
):

    send_email(
        request.to_email,
        request.subject,
        request.body
    )

    return {
        "success": True
    }