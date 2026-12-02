import redis
import json

redis_client = redis.Redis(host="redis", port=6379, db=0)

RETRY_RULES_KEY = "retry_rules"
RETRY_COUNT_PREFIX = "retry_count:"

DEFAULT_RULES = {
    "auto_retry_enabled": True,
    "max_retries": 3,
    "retry_delay_seconds": 30
}

def load_retry_rules():
    raw = redis_client.get(RETRY_RULES_KEY)
    if not raw:
        return DEFAULT_RULES
    try:
        return json.loads(raw)
    except:
        return DEFAULT_RULES

def save_retry_rules(rules: dict):
    redis_client.set(RETRY_RULES_KEY, json.dumps(rules))

def get_retry_count(claim_id: str):
    raw = redis_client.get(f"{RETRY_COUNT_PREFIX}{claim_id}")
    if not raw:
        return 0
    try:
        return int(raw)
    except:
        return 0

def increment_retry_count(claim_id: str):
    current = get_retry_count(claim_id)
    redis_client.set(f"{RETRY_COUNT_PREFIX}{claim_id}", current + 1)

def clear_retry_count(claim_id: str):
    redis_client.delete(f"{RETRY_COUNT_PREFIX}{claim_id}")
