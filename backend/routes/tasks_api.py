from fastapi import APIRouter
from typing import Dict, Any
import httpx

router = APIRouter(prefix="/tasks", tags=["tasks"])

BASE_URL = "http://127.0.0.1:8000"


# ============================================================
# TRIGGER CLAIM PIPELINE (ASYNC)
# ============================================================

@router.post("/run-claim")
async def run_claim_task(payload: Dict[str, Any]):
    claim_id = payload.get("claim_id")
    if not claim_id:
        return {"error": "claim_id is required"}

    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/celery/run-claim", json={"claim_id": claim_id})
        return r.json()


# ============================================================
# TRIGGER PATIENT PIPELINE (ASYNC)
# ============================================================

@router.post("/run-patient")
async def run_patient_task(payload: Dict[str, Any]):
    patient_id = payload.get("patient_id")
    if not patient_id:
        return {"error": "patient_id is required"}

    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/celery/run-patient", json={"patient_id": patient_id})
        return r.json()


# ============================================================
# TRIGGER DAILY CYCLE (ASYNC)
# ============================================================

@router.post("/run-daily")
async def run_daily_task():
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/celery/run-daily")
        return r.json()


# ============================================================
# CHECK TASK STATUS
# ============================================================

@router.get("/status/{task_id}")
async def get_task_status(task_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/celery/status/{task_id}")
        return r.json()


# ============================================================
# LIST ACTIVE QUEUES
# ============================================================

@router.get("/queues")
async def list_queues():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/celery/queues")
        return r.json()


# ============================================================
# LIST SCHEDULED JOBS (CELERY BEAT)
# ============================================================

@router.get("/schedule")
async def list_schedule():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/celery/schedule")
        return r.json()
