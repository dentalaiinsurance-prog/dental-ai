from fastapi import APIRouter
from typing import Dict, Any
from celery import Celery
from celery.result import AsyncResult
import os
import redis
import time

router = APIRouter(prefix="/monitoring", tags=["monitoring"])

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "automation_monitor",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

redis_client = redis.Redis.from_url(REDIS_URL)


# ============================================================
# WORKER HEALTH CHECK
# ============================================================

@router.get("/worker-health")
async def worker_health() -> Dict[str, Any]:
    try:
        ping = celery_app.control.ping(timeout=1.0)
        return {
            "status": "healthy" if ping else "unreachable",
            "workers": ping,
        }
    except Exception as e:
        return {"status": "error", "detail": str(e)}


# ============================================================
# QUEUE DEPTH
# ============================================================

@router.get("/queue-depth")
async def queue_depth() -> Dict[str, Any]:
    queues = ["claims", "patients", "daily"]
    depths = {}

    for q in queues:
        try:
            key = f"celery:{q}"
            depth = redis_client.llen(key)
            depths[q] = depth
        except Exception:
            depths[q] = "unavailable"

    return {"queues": depths}


# ============================================================
# TASK THROUGHPUT (last 60 seconds)
# ============================================================

@router.get("/throughput")
async def throughput() -> Dict[str, Any]:
    now = int(time.time())
    window = 60

    try:
        count = redis_client.zcount("celery:completed", now - window, now)
        return {
            "window_seconds": window,
            "completed_tasks": count,
            "tasks_per_second": round(count / window, 3),
        }
    except Exception:
        return {"error": "throughput metrics unavailable"}


# ============================================================
# FAILED TASKS (last 100)
# ============================================================

@router.get("/failures")
async def failures() -> Dict[str, Any]:
    try:
        failed = redis_client.lrange("celery:failed", 0, 99)
        decoded = [f.decode("utf-8") for f in failed]
        return {"failed_tasks": decoded}
    except Exception:
        return {"error": "failure log unavailable"}


# ============================================================
# AUTOMATION PERFORMANCE SUMMARY
# ============================================================

@router.get("/performance")
async def performance() -> Dict[str, Any]:
    try:
        claims_depth = redis_client.llen("celery:claims")
        patients_depth = redis_client.llen("celery:patients")
        daily_depth = redis_client.llen("celery:daily")

        completed_last_hour = redis_client.zcount(
            "celery:completed",
            int(time.time()) - 3600,
            int(time.time())
        )

        return {
            "queue_depth": {
                "claims": claims_depth,
                "patients": patients_depth,
                "daily": daily_depth,
            },
            "completed_last_hour": completed_last_hour,
            "avg_tasks_per_minute": round(completed_last_hour / 60, 2),
        }
    except Exception:
        return {"error": "performance metrics unavailable"}
