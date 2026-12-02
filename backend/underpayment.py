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

def detect_underpayments(eob_data, claim_data):
    payer = claim_data.get("payer", "").lower()
    schedule = get_fee_schedule(payer)

    results = []

    for item in eob_data.get("line_items", []):
        code = item.get("procedure_code")
        submitted = float(item.get("submitted_fee", 0))
        paid = float(item.get("paid_amount", 0))

        # Allowed amount from fee schedule OR fallback to EOB allowed
        allowed = float(schedule.get(code, item.get("allowed_amount", 0)))

        # Underpayment: paid < allowed
        if paid < allowed:
            results.append({
                "code": "UNDERPAYMENT",
                "procedure_code": code,
                "message": f"Payer paid ${paid} but allowed ${allowed}.",
                "severity": "error"
            })

        # Allowed amount lower than submitted fee
        if allowed < submitted:
            results.append({
                "code": "LOW_ALLOWED_AMOUNT",
                "procedure_code": code,
                "message": f"Allowed amount ${allowed} is lower than submitted fee ${submitted}.",
                "severity": "warning"
            })

    return results
