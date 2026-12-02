from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db import models
from backend.auth.jwt import get_current_user
from backend.claims.category_tags import (
    add_category_tag,
    remove_category_tag,
    list_category_tags
)

router = APIRouter(prefix="/claim-category-tags", tags=["Claim Category Tags"])


@router.post("/{claim_id}/add")
def add_tag(
    claim_id: int,
    tag_name: str,
    color: str = "",
    description: str = "",
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    tag = add_category_tag(
        db=db,
        claim_id=claim_id,
        user_id=user.id,
        tag_name=tag_name,
        color=color,
        description=description
    )

    return tag


@router.delete("/remove/{tag_id}")
def delete_tag(
    tag_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    removed = remove_category_tag(db, tag_id)

    if not removed:
        raise HTTPException(status_code=404, detail="Tag not found")

    return {"message": "Tag removed"}


@router.get("/{claim_id}")
def get_tags(
    claim_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    claim = db.query(models.Claim).filter(models.Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    tags = list_category_tags(db, claim_id)
    return tags
