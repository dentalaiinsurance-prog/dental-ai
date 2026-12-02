import csv
import redis

# Redis connection (docker service name: redis)
r = redis.Redis(host="redis", port=6379, decode_responses=True)

def import_fee_schedule(payer: str, file_path: str):
    key = f"fee_schedule:{payer.lower()}"
    schedule = {}

    with open(file_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            code = row.get("code")
            allowed = float(row.get("allowed_amount", 0))
            schedule[code] = allowed

    r.hset(key, mapping=schedule)
    return {"status": "ok", "imported": len(schedule)}

def get_fee_schedule(payer: str):
    key = f"fee_schedule:{payer.lower()}"
    return r.hgetall(key)
