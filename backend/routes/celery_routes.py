from fastapi import APIRouter
from typing import Dict, Any
from celery.result import AsyncResult
from celery import Celery
import os

router = APIRouter(prefix="/celery", tags=["celery"])

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "automation_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
)


# ============================================================
# TRIGGER CLAIM PIPELINE
# ============================================================

@router.post("/run-claim")
async def run_claim(payload: Dict[str, Any]):
    claim_id = payload.get("claim_id")
    if not claim_id:
        return {"error": "claim_id is required"}

    task = celery_app.send_task("tasks.run_claim_pipeline", args=[claim_id])
    return {"task_id": task.id, "status": "queued"}


# ============================================================
# TRIGGER PATIENT PIPELINE
# ============================================================

@router.post("/run-patient")
async def run_patient(payload: Dict[str, Any]):
    patient_id = payload.get("patient_id")
    if not patient_id:
        return {"error": "patient_id is required"}

    task = celery_app.send_task("tasks.run_patient_pipeline", args=[patient_id])
    return {"task_id": task.id, "status": "queued"}


# ============================================================
# TRIGGER DAILY CYCLE
# ============================================================

@router.post("/run-daily")
async def run_daily():
    task = celery_app.send_task("tasks.run_daily_cycle")
    return {"task_id": task.id, "status": "queued"}


# ============================================================
# CHECK TASK STATUS
# ============================================================

@router.get("/status/{task_id}")
async def get_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {
        "task_id": task_id,
        "state": result.state,
        "result": result.result if result.ready() else None,
    }


# ============================================================
# LIST ACTIVE QUEUES
# ============================================================

@router.get("/queues")
async def queues():
    # Celery doesn't expose queues directly; this is a placeholder
    return {
        "queues": [
            "claims",
            "patients",
            "daily",
        ]
    }


# ============================================================
# LIST SCHEDULED JOBS (CELERY BEAT)
# ============================================================

@router.get("/schedule")
async def schedule():
    return {
        "scheduled_jobs": [
            {
                "name": "daily-automation-cycle",
                "schedule": "daily at 2:00 AM",
                "task": "tasks.run_daily_cycle",
            },
            {
                "name": "hourly-claim-status-refresh",
                "schedule": "hourly",
                "task": "tasks.run_claim_pipeline",
            },
            {
                "name": "nightly-eob-era-ingestion",
                "schedule": "daily at 3:00 AM",
                "task": "tasks.run_daily_cycle",
            },
            {
                "name": "weekly-payer-performance",
                "schedule": "Sunday at 4:00 AM",
                "task": "tasks.run_claim_pipeline",
            },
            {
                "name": "monthly-cleanup",
                "schedule": "1st of month at 5:00 AM",
                "task": "tasks.run_daily_cycle",
            },
        ]
    }
