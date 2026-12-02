from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def create_task(
    db: Session,
    claim_id: int,
    assigned_to: int,
    title: str,
    description: str = "",
    due_date: datetime = None
):
    """
    Create a task for a claim.
    """

    task = models.ClaimTask(
        claim_id=claim_id,
        assigned_to=assigned_to,
        title=title,
        description=description,
        due_date=due_date,
        status="open",
        created_at=datetime.utcnow()
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


def update_task_status(
    db: Session,
    task_id: int,
    new_status: str
):
    """
    Update the status of a task.
    """

    task = db.query(models.ClaimTask).filter(models.ClaimTask.id == task_id).first()

    if not task:
        return None

    task.status = new_status
    task.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(task)

    return task


def list_tasks(db: Session, claim_id: int):
    """
    Return all tasks for a claim.
    """

    return (
        db.query(models.ClaimTask)
        .filter(models.ClaimTask.claim_id == claim_id)
        .order_by(models.ClaimTask.created_at.asc())
        .all()
    )
