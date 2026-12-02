from celery.schedules import crontab
from celery import Celery
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "automation_scheduler",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

# ============================================================
# IMPORT TASKS FROM WORKER
# ============================================================

celery_app.conf.imports = (
    "celery_worker",  # this loads tasks.run_claim_pipeline, etc.
)

# ============================================================
# CELERY BEAT SCHEDULE
# ============================================================

celery_app.conf.beat_schedule = {

    # --------------------------------------------------------
    # DAILY AUTOMATION CYCLE — runs at 2:00 AM
    # --------------------------------------------------------
    "daily-automation-cycle": {
        "task": "tasks.run_daily_cycle",
        "schedule": crontab(hour=2, minute=0),
    },

    # --------------------------------------------------------
    # HOURLY CLAIM STATUS REFRESH
    # --------------------------------------------------------
    "hourly-claim-status-refresh": {
        "task": "tasks.run_claim_pipeline",
        "schedule": crontab(minute=0),
        "args": (0,),  # special mode: worker will refresh all claims
    },

    # --------------------------------------------------------
    # NIGHTLY EOB/ERA INGESTION — runs at 3:00 AM
    # --------------------------------------------------------
    "nightly-eob-era-ingestion": {
        "task": "tasks.run_daily_cycle",
        "schedule": crontab(hour=3, minute=0),
    },

    # --------------------------------------------------------
    # WEEKLY PAYER PERFORMANCE ANALYSIS — Sunday at 4:00 AM
    # --------------------------------------------------------
    "weekly-payer-performance": {
        "task": "tasks.run_claim_pipeline",
        "schedule": crontab(hour=4, minute=0, day_of_week="sun"),
        "args": (0,),  # special mode: worker will analyze all claims
    },

    # --------------------------------------------------------
    # MONTHLY CLEANUP — first day of month at 5:00 AM
    # --------------------------------------------------------
    "monthly-cleanup": {
        "task": "tasks.run_daily_cycle",
        "schedule": crontab(hour=5, minute=0, day_of_month="1"),
    },
}

# ============================================================
# CELERY BEAT CONFIG
# ============================================================

celery_app.conf.timezone = "America/Phoenix"
celery_app.conf.worker_max_tasks_per_child = 1000
celery_app.conf.broker_connection_retry_on_startup = True
