from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.tasks import create_task, update_task_status, list_tasks

router = APIRouter(prefix="/claim-tasks", tags=["Claim Tasks"])


@router.post("/{claim_id}/create")
def create_claim_task(
    claim_id: int,
    title: str,
    description: str = "",
    assigned_to: int = None,
    due_date: datetime = None,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    # If no assigned_to provided, assign to current user
    assigned_user = assigned_to if assigned_to else user.id

    task = create_task(
        db=db,
        claim_id=claim_id,
        assigned_to=assigned_user,
        title=title,
        description=description,
        due_date=due_date
    )

    return task


@router.post("/update/{task_id}")
def update_task(
    task_id: int,
    new_status: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = update_task_status(db, task_id, new_status)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.get("/{claim_id}")
def get_claim_tasks(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    tasks = list_tasks(db, claim_id)
    return tasks
