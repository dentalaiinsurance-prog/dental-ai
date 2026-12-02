import requests

BASE_URL = "http://127.0.0.1:8000"

# -----------------------------
# LOGIN
# -----------------------------
def login(username, password):
    payload = {"username": username, "password": password}
    r = requests.post(f"{BASE_URL}/login", json=payload)
    return r.json()


# -----------------------------
# GENERIC POST HELPER
# -----------------------------
def api_post(endpoint, payload):
    r = requests.post(
        f"{BASE_URL}{endpoint}",
        json=payload
    )

    try:
        return r.json()
    except Exception:
        return {
            "status_code": r.status_code,
            "response": r.text
        }
# -----------------------------
# GENERIC GET HELPER
# -----------------------------
def api_get(endpoint, params=None):
    r = requests.get(
        f"{BASE_URL}{endpoint}",
        params=params
    )

    try:
        return r.json()
    except Exception:
        return {
            "status_code": r.status_code,
            "response": r.text
        }

# -----------------------------
# GENERIC FILE UPLOAD HELPER
# -----------------------------
def api_upload(endpoint, field_name, file_data, filename):
    files = {
        field_name: (
            filename,
            file_data,
            "application/pdf"
        )
    }

    r = requests.post(
        f"{BASE_URL}{endpoint}",
        files=files
    )

    try:
        return r.json()
    except Exception:
        return {
            "status_code": r.status_code,
            "response": r.text
        }


# -----------------------------
# EOB EXTRACTION
# -----------------------------
def extract_eob(text):
    payload = {"text": text}
    r = requests.post(f"{BASE_URL}/extract-eob", json=payload)
    return r.json()


# -----------------------------
# RULES ENGINE
# -----------------------------
def check_rules(claim_id, procedures, amount):
    payload = {
        "claim_id": claim_id,
        "procedures": procedures,
        "amount": amount
    }
    r = requests.post(f"{BASE_URL}/check-rules", json=payload)
    return r.json()


def get_rules():
    r = requests.get(f"{BASE_URL}/rules")
    return r.json()


def update_rule(rule_id, definition):
    payload = {"rule_id": rule_id, "definition": definition}
    r = requests.post(f"{BASE_URL}/rules/update", json=payload)
    return r.json()


# -----------------------------
# CLAIM TIMELINE
# -----------------------------
def get_claim_history(claim_id):
    r = requests.get(f"{BASE_URL}/claim/history?claim_id={claim_id}")
    return r.json()


# -----------------------------
# UNDERPAYMENT MODULE
# -----------------------------
def get_underpayment_list():
    r = requests.get(f"{BASE_URL}/underpayments/list")
    return r.json()


def get_underpayment_details(claim_id):
    r = requests.get(f"{BASE_URL}/underpayments/details/{claim_id}")
    return r.json()


def resolve_underpayment(claim_id, note):
    payload = {"claim_id": claim_id, "note": note}
    r = requests.post(f"{BASE_URL}/underpayments/resolve", json=payload)
    return r.json()


def reject_underpayment(claim_id, note):
    payload = {"claim_id": claim_id, "note": note}
    r = requests.post(f"{BASE_URL}/underpayments/reject", json=payload)
    return r.json()


# -----------------------------
# DENIAL PREDICTION (ML)
# -----------------------------
def predict_denial(payload):
    r = requests.post(
        f"{BASE_URL}/ml/denial-prediction",
        json=payload
    )
    return r.json()


# -----------------------------
# CARRIER ANALYZER
# -----------------------------
def analyze_carrier(payer_name):
    payload = {"payer": payer_name}
    r = requests.post(
        f"{BASE_URL}/carrier/analyze",
        json=payload
    )
    return r.json()


# -----------------------------
# AUTOMATION QUEUE
# -----------------------------
def get_automation_queue():
    r = requests.get(f"{BASE_URL}/automation/queue")
    return r.json()


def run_automation(claim_id):
    payload = {"claim_id": claim_id}
    r = requests.post(
        f"{BASE_URL}/automation/run",
        json=payload
    )
    return r.json()


# -----------------------------
# APPEAL PACKET GENERATOR
# -----------------------------
def generate_appeal_packet(payload):
    r = requests.post(
        f"{BASE_URL}/appeals/generate",
        json=payload
    )
    return r.json()


# -----------------------------
# BULK CLAIM IMPORT
# -----------------------------
def bulk_import_claims(files):
    upload_files = [
        ("files", (f.name, f.read(), "application/pdf"))
        for f in files
    ]

    r = requests.post(
        f"{BASE_URL}/claims/bulk-import",
        files=upload_files
    )

    return r.json()


# -----------------------------
# CLAIM AUDIT REPORT
# -----------------------------
def run_claim_audit(claim_id):
    r = requests.get(
        f"{BASE_URL}/automation/run/{claim_id}"
    )
    return r.json()


# -----------------------------
# PAYER CONTRACT MANAGER
# -----------------------------
def get_contracts():
    r = requests.get(f"{BASE_URL}/contracts")
    return r.json()


def save_contract(contract):
    r = requests.post(
        f"{BASE_URL}/contracts/save",
        json=contract
    )
    return r.json()


def delete_contract(contract_id):
    r = requests.delete(
        f"{BASE_URL}/contracts/{contract_id}"
    )
    return r.json()


# -----------------------------
# CLAIM COMPARISON
# -----------------------------
def compare_claims(claim_id_1, claim_id_2):
    payload = {
        "claim_1": claim_id_1,
        "claim_2": claim_id_2
    }

    r = requests.post(
        f"{BASE_URL}/claims/compare",
        json=payload
    )

    return r.json()


# -----------------------------
# PAYER PERFORMANCE DASHBOARD
# -----------------------------
def get_payer_performance():
    r = requests.get(
        f"{BASE_URL}/payer/performance"
    )
    return r.json()


# -----------------------------
# CLAIM BATCH ANALYZER
# -----------------------------
def analyze_claim_batch():
    r = requests.get(
        f"{BASE_URL}/claims/batch-analysis"
    )
    return r.json()


# -----------------------------
# PROVIDER PRODUCTIVITY DASHBOARD
# -----------------------------
def get_provider_productivity():
    r = requests.get(
        f"{BASE_URL}/provider/productivity"
    )
    return r.json()


# -----------------------------
# OCR DOCUMENT INGESTION
# -----------------------------
def ocr_ingest(files):
    upload_files = [
        ("files", (f.name, f.read(), "application/octet-stream"))
        for f in files
    ]

    r = requests.post(
        f"{BASE_URL}/ocr/ingest",
        files=upload_files
    )

    return r.json()


# -----------------------------
# ERA INGESTION & DASHBOARD
# -----------------------------
def ingest_era(files):
    upload_files = [
        ("files", (f.name, f.read(), "text/plain"))
        for f in files
    ]

    r = requests.post(
        f"{BASE_URL}/era/ingest",
        files=upload_files
    )

    return r.json()


def get_era_dashboard():
    r = requests.get(
        f"{BASE_URL}/era/dashboard"
    )
    return r.json()


# -----------------------------
# REAL-TIME CLAIM STATUS TRACKER
# -----------------------------
def get_claim_status(claim_id):
    r = requests.get(
        f"{BASE_URL}/claim/status?claim_id={claim_id}"
    )
    return r.json()


def refresh_all_claim_statuses():
    r = requests.get(
        f"{BASE_URL}/claim/status/refresh-all"
    )
    return r.json()


# -----------------------------
# PATIENT LEDGER + AR DASHBOARD
# -----------------------------
def get_patient_ledger(patient_id):
    r = requests.get(
        f"{BASE_URL}/ledger?patient_id={patient_id}"
    )
    return r.json()


def get_ar_dashboard():
    r = requests.get(
        f"{BASE_URL}/ar/dashboard"
    )
    return r.json()


# -----------------------------
# PATIENT COMMUNICATION CENTER
# -----------------------------
def send_message(payload):
    r = requests.post(
        f"{BASE_URL}/communication/send",
        json=payload
    )
    return r.json()


def get_message_history(patient_id):
    r = requests.get(
        f"{BASE_URL}/communication/history?patient_id={patient_id}"
    )
    return r.json()


def send_bulk_messages(payload):
    r = requests.post(
        f"{BASE_URL}/communication/bulk",
        json=payload
    )
    return r.json()


# -----------------------------
# INSURANCE ELIGIBILITY VERIFICATION
# -----------------------------
def check_eligibility(payload):
    r = requests.post(
        f"{BASE_URL}/eligibility/check",
        json=payload
    )
    return r.json()


def bulk_eligibility():
    return {
        "status": "not_implemented",
        "message": "Bulk eligibility verification has not been implemented yet."
    }