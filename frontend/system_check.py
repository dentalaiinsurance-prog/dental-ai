import requests
import json

BASE = "http://127.0.0.1:8000"

def check(name, func):
    print(f"\n=== Checking {name} ===")
    try:
        result = func()
        print("OK:", result)
    except Exception as e:
        print("ERROR:", e)

def check_health():
    return requests.get(f"{BASE}/health").text

def check_login():
    payload = {"username": "roman", "password": "test"}
    r = requests.post(f"{BASE}/login", json=payload)
    return r.json()

def check_eob():
    payload = {"text": "TEST EOB SAMPLE"}
    r = requests.post(f"{BASE}/extract-eob", json=payload)
    return r.json()

def check_rules():
    payload = {"claim_id": "123", "procedures": ["D1110"], "amount": 100}
    r = requests.post(f"{BASE}/check-rules", json=payload)
    return r.json()

def check_rules_list():
    r = requests.get(f"{BASE}/rules")
    return r.json()

def check_rule_update():
    payload = {"rule_id": "1", "definition": "amount > 0"}
    r = requests.post(f"{BASE}/rules/update", json=payload)
    return r.json()

def check_settings():
    r = requests.get(f"{BASE}/settings")
    return r.json()

# Run all checks
check("Backend Health", check_health)
check("Login Endpoint", check_login)
check("EOB Extraction", check_eob)
check("Rules Engine", check_rules)
check("Rules List", check_rules_list)
check("Rule Update", check_rule_update)
check("Settings Endpoint", check_settings)

print("\n=== SYSTEM CHECK COMPLETE ===")
