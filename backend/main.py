from fastapi import FastAPI

from backend.db.database import Base, engine

# Database Models
from backend.db.subscription_model import Subscription
from backend.db.claim_document_model import ClaimDocument
from backend.db.audit_log_model import AuditLog
from backend.db.practice_model import Practice

# Core Routers
from backend.routes.auth_api import router as auth_router
from backend.routes.claim_api import router as claim_router
from backend.routes.claim_service_api import router as claim_service_router
from backend.routes.eob_api import router as eob_router
from backend.routes.underpayment_api import router as underpayment_router
from backend.routes.denial_prediction_api import router as denial_router
from backend.routes.appeal_api import router as appeal_router
from backend.routes.submission_api import router as submission_router
from backend.routes.payer_response_api import router as payer_response_router
from backend.routes.clinic_api import router as clinic_router
from backend.routes.user_management_api import router as user_management_router
from backend.routes.reporting_api import router as reporting_router
from backend.routes.pdf_export_api import router as pdf_router

# OCR
from backend.ocr.routes import router as ocr_router

# Billing
from backend.routes.billing_api import router as billing_router

# Subscriptions
from backend.routes.subscription_api import router as subscription_router

# Claim Parser
from backend.routes.claim_parser_api import router as claim_parser_router

# Underpayment Detection
from backend.routes.underpayment_detector_api import (
    router as underpayment_detector_router
)

# Appeal Generator
from backend.routes.appeal_generator_api import (
    router as appeal_generator_router
)

# Claim History
from backend.routes.claim_document_api import (
    router as claim_document_router
)

# Claim Pipeline
from backend.routes.claim_pipeline_api import (
    router as claim_pipeline_router
)

# Open Dental
from backend.routes.open_dental_api import (
    router as open_dental_router
)

# Open Dental Pipeline
from backend.routes.open_dental_pipeline_api import (
    router as open_dental_pipeline_router
)

# Revenue Dashboard
from backend.routes.revenue_dashboard_api import (
    router as revenue_dashboard_router
)

# Audit Logs
from backend.routes.audit_api import (
    router as audit_router
)

# Email
from backend.routes.email_api import (
    router as email_router
)

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI Application
app = FastAPI(
    title="Dental AI Backend",
    version="1.0.0"
)

# Register Routers

app.include_router(auth_router)

app.include_router(claim_router)

app.include_router(claim_service_router)

app.include_router(eob_router)

app.include_router(underpayment_router)

app.include_router(denial_router)

app.include_router(appeal_router)

app.include_router(submission_router)

app.include_router(payer_response_router)

app.include_router(clinic_router)

app.include_router(user_management_router)

app.include_router(reporting_router)

app.include_router(pdf_router)

app.include_router(ocr_router)

app.include_router(billing_router)

app.include_router(subscription_router)

app.include_router(claim_parser_router)

app.include_router(underpayment_detector_router)

app.include_router(appeal_generator_router)

app.include_router(claim_document_router)

app.include_router(claim_pipeline_router)

app.include_router(open_dental_router)

app.include_router(open_dental_pipeline_router)

app.include_router(revenue_dashboard_router)

app.include_router(audit_router)

app.include_router(email_router)


@app.get("/")
def root():
    return {
        "message": "Dental AI Backend Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }