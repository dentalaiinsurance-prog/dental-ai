from sqlalchemy.orm import Session
from models import (
    Claim, EOB, Submission, PayerResponse,
    Appeal, Documentation, DatasetSample
)

# ---------------------------------------------------------
# Claim CRUD
# ---------------------------------------------------------
def save_claim(db: Session, claim_json: dict):
    obj = Claim(
        procedure_code=claim_json.get("procedure_code"),
        payer=claim_json.get("payer"),
        claim_json=claim_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# EOB CRUD
# ---------------------------------------------------------
def save_eob(db: Session, claim_id: int, eob_json: dict):
    obj = EOB(
        claim_id=claim_id,
        eob_json=eob_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# Submission CRUD
# ---------------------------------------------------------
def save_submission(db: Session, submission_json: dict):
    obj = Submission(
        submission_id=submission_json.get("submission_id"),
        procedure_code=submission_json.get("procedure_code"),
        payer=submission_json.get("payer"),
        submission_json=submission_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# Payer Response CRUD
# ---------------------------------------------------------
def save_payer_response(db: Session, response_json: dict):
    obj = PayerResponse(
        submission_id=response_json.get("submission_id"),
        procedure_code=response_json.get("procedure_code"),
        response_json=response_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# Appeal CRUD
# ---------------------------------------------------------
def save_appeal(db: Session, appeal_json: dict):
    obj = Appeal(
        procedure_code=appeal_json.get("procedure_code"),
        payer=appeal_json.get("payer"),
        appeal_json=appeal_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# Documentation CRUD
# ---------------------------------------------------------
def save_documentation(db: Session, procedure_code: str, documentation_json: dict):
    obj = Documentation(
        procedure_code=procedure_code,
        documentation_json=documentation_json
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------------------------------------------------
# Dataset CRUD
# ---------------------------------------------------------
def save_dataset_sample(db: Session, raw_json: dict, features: dict, vector: list, label: int):
    obj = DatasetSample(
        raw_json=raw_json,
        features=features,
        vector=vector,
        label=label
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
