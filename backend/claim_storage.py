import redis
import json

redis_client = redis.Redis(host="redis", port=6379, db=0)

CLAIM_KEY_PREFIX = "claim:"

def save_claim(claim: dict):
    claim_id = claim.get("claim_id")
    if not claim_id:
        raise ValueError("claim_id is required")

    redis_client.set(f"{CLAIM_KEY_PREFIX}{claim_id}", json.dumps(claim))

def get_claim(claim_id: str):
    data = redis_client.get(f"{CLAIM_KEY_PREFIX}{claim_id}")
    if not data:
        return None
    return json.loads(data)

def list_claims():
    keys = redis_client.keys(f"{CLAIM_KEY_PREFIX}*")
    claims = []
    for key in keys:
        raw = redis_client.get(key)
        if raw:
            claims.append(json.loads(raw))
    return claims
