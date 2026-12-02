from datetime import datetime
from sqlalchemy.orm import Session
from backend.db import models


def add_category_tag(
    db: Session,
    claim_id: int,
    user_id: int,
    tag_name: str,
    color: str = "",
    description: str = ""
):
    """
    Add a category tag to a claim.
    """

    tag = models.ClaimCategoryTag(
        claim_id=claim_id,
        user_id=user_id,
        tag_name=tag_name,
        color=color,
        description=description,
        timestamp=datetime.utcnow()
    )

    db.add(tag)
    db.commit()
    db.refresh(tag)

    return tag


def remove_category_tag(db: Session, tag_id: int):
    """
    Remove a category tag from a claim.
    """

    tag = db.query(models.ClaimCategoryTag).filter(models.ClaimCategoryTag.id == tag_id).first()

    if not tag:
        return None

    db.delete(tag)
    db.commit()

    return True


def list_category_tags(db: Session, claim_id: int):
    """
    Return all category tags for a claim.
    """

    return (
        db.query(models.ClaimCategoryTag)
        .filter(models.ClaimCategoryTag.claim_id == claim_id)
        .order_by(models.ClaimCategoryTag.timestamp.asc())
        .all()
    )
