from fastapi import APIRouter
import os

from backend.integrations.open_dental import (
    OpenDentalClient
)

router = APIRouter(
    prefix="/open-dental",
    tags=["Open Dental"]
)


@router.get("/test")
def test_connection():

    return {
        "status": "Open Dental router loaded"
    }


@router.get("/patients")
def get_patients():

    client = OpenDentalClient(
        os.getenv("OPEN_DENTAL_URL"),
        os.getenv("OPEN_DENTAL_API_KEY")
    )

    return client.get_patients()


@router.get("/claims")
def get_claims():

    client = OpenDentalClient(
        os.getenv("OPEN_DENTAL_URL"),
        os.getenv("OPEN_DENTAL_API_KEY")
    )

    return client.get_claims()