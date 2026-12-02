import os
from pydantic import BaseSettings
from typing import List


class Settings(BaseSettings):
    # ============================================================
    # ENVIRONMENT
    # ============================================================
    ENV: str = os.getenv("ENV", "development")  # development | staging | production

    # ============================================================
    # DATABASE
    # ============================================================
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./automation.db")

    # ============================================================
    # REDIS / CELERY
    # ============================================================
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # ============================================================
    # SECURITY
    # ============================================================
    API_KEY: str = os.getenv("API_KEY", "supersecretkey123")
    ALLOWED_IPS: List[str] = os.getenv("ALLOWED_IPS", "127.0.0.1,localhost").split(",")
    DENIED_IPS: List[str] = os.getenv("DENIED_IPS", "").split(",")

    # ============================================================
    # LOGGING
    # ============================================================
    LOG_DIR: str = os.getenv("LOG_DIR", "logs")

    # ============================================================
    # FEATURE FLAGS
    # ============================================================
    ENABLE_UNDERPAYMENT_PIPELINE: bool = os.getenv("ENABLE_UNDERPAYMENT_PIPELINE", "true") == "true"
    ENABLE_APPEALS_PIPELINE: bool = os.getenv("ENABLE_APPEALS_PIPELINE", "true") == "true"
    ENABLE_PATIENT_PIPELINE: bool = os.getenv("ENABLE_PATIENT_PIPELINE", "true") == "true"
    ENABLE_DAILY_CYCLE: bool = os.getenv("ENABLE_DAILY_CYCLE", "true") == "true"

    # ============================================================
    # PIPELINE CONFIGURATION
    # ============================================================
    CLAIM_PIPELINE_STEPS: List[str] = os.getenv(
        "CLAIM_PIPELINE_STEPS",
        "eligibility,audit,denial_prediction,status,eob,era,underpayment,appeal"
    ).split(",")

    PATIENT_PIPELINE_STEPS: List[str] = os.getenv(
        "PATIENT_PIPELINE_STEPS",
        "notes,treatment,communication"
    ).split(",")

    # ============================================================
    # API ENDPOINTS
    # ============================================================
    BASE_URL: str = os.getenv("BASE_URL", "http://127.0.0.1:8000")


settings = Settings()
