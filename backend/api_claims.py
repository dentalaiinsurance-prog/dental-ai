from fastapi import APIRouter
import os
import json

router = APIRouter()

CLAIMS_DIR = "processed_claims"
os.makedirs(CLAIMS_DIR, exist_ok=True)


@router.get("/claims/list")
def list_claims():
    claims = []

    for filename in os.listdir(CLAIMS_DIR):
        if filename.endswith(".json"):
            path = os.path.join(CLAIMS_DIR, filename)
            with open(path, "r") as f:
                claims.append(json.load(f))

    return {"claims": claims}
