from fastapi import APIRouter, UploadFile, File, Form
from typing import List, Dict, Any
import httpx

router = APIRouter(prefix="/", tags=["api"])

BASE_URL = "http://127.0.0.1:8000"


# ============================================================
# LOGIN
# ============================================================

@router.post("/login")
async def login(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/login", json=payload)
        return r.json()


# ============================================================
# EOB EXTRACTION
# ============================================================

@router.post("/extract-eob")
async def extract_eob(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/extract-eob", json=payload)
        return r.json()


# ============================================================
# RULES ENGINE
# ============================================================

@router.get("/rules")
async def get_rules():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/rules")
        return r.json()

@router.post("/rules/update")
async def update_rule(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/rules/update", json=payload)
        return r.json()


# ============================================================
# CLAIM TIMELINE
# ============================================================

@router.get("/claim/history")
async def claim_history(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claim/history?claim_id={claim_id}")
        return r.json()


# ============================================================
# UNDERPAYMENT MODULE
# ============================================================

@router.get("/underpayments/list")
async def underpayment_list():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/underpayments/list")
        return r.json()

@router.get("/underpayments/details/{claim_id}")
async def underpayment_details(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/underpayments/details/{claim_id}")
        return r.json()

@router.post("/underpayments/resolve")
async def resolve_underpayment(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/underpayments/resolve", json=payload)
        return r.json()

@router.post("/underpayments/reject")
async def reject_underpayment(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/underpayments/reject", json=payload)
        return r.json()


# ============================================================
# DENIAL PREDICTION
# ============================================================

@router.post("/ml/denial-prediction")
async def denial_prediction(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/ml/denial-prediction", json=payload)
        return r.json()


# ============================================================
# CARRIER ANALYZER
# ============================================================

@router.post("/carrier/analyze")
async def carrier_analyze(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/carrier/analyze", json=payload)
        return r.json()


# ============================================================
# AUTOMATION QUEUE
# ============================================================

@router.get("/automation/queue")
async def automation_queue():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/automation/queue")
        return r.json()

@router.post("/automation/run")
async def automation_run(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/automation/run", json=payload)
        return r.json()


# ============================================================
# APPEAL PACKET GENERATOR
# ============================================================

@router.post("/appeals/generate")
async def generate_appeal(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/appeals/generate", json=payload)
        return r.json()


# ============================================================
# BULK CLAIM IMPORT
# ============================================================

@router.post("/claims/bulk-import")
async def bulk_import(files: List[UploadFile] = File(...)):
    upload_files = [("files", (f.filename, await f.read(), "application/pdf")) for f in files]
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/claims/bulk-import", files=upload_files)
        return r.json()


# ============================================================
# CLAIM AUDIT REPORT
# ============================================================

@router.get("/automation/run/{claim_id}")
async def claim_audit(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/automation/run/{claim_id}")
        return r.json()


# ============================================================
# PAYER CONTRACT MANAGER
# ============================================================

@router.get("/contracts")
async def get_contracts():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/contracts")
        return r.json()

@router.post("/contracts/save")
async def save_contract(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/contracts/save", json=payload)
        return r.json()

@router.delete("/contracts/{contract_id}")
async def delete_contract(contract_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.delete(f"{BASE_URL}/contracts/{contract_id}")
        return r.json()


# ============================================================
# CLAIM COMPARISON
# ============================================================

@router.post("/claims/compare")
async def compare_claims(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/claims/compare", json=payload)
        return r.json()


# ============================================================
# PAYER PERFORMANCE DASHBOARD
# ============================================================

@router.get("/payer/performance")
async def payer_performance():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/payer/performance")
        return r.json()


# ============================================================
# CLAIM BATCH ANALYZER
# ============================================================

@router.get("/claims/batch-analysis")
async def batch_analysis():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claims/batch-analysis")
        return r.json()


# ============================================================
# PROVIDER PRODUCTIVITY DASHBOARD
# ============================================================

@router.get("/provider/productivity")
async def provider_productivity():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/provider/productivity")
        return r.json()


# ============================================================
# OCR DOCUMENT INGESTION
# ============================================================

@router.post("/ocr/ingest")
async def ocr_ingest(files: List[UploadFile] = File(...)):
    upload_files = [("files", (f.filename, await f.read(), "application/octet-stream")) for f in files]
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/ocr/ingest", files=upload_files)
        return r.json()


# ============================================================
# ERA INGESTION & DASHBOARD
# ============================================================

@router.post("/era/ingest")
async def era_ingest(files: List[UploadFile] = File(...)):
    upload_files = [("files", (f.filename, await f.read(), "text/plain")) for f in files]
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/era/ingest", files=upload_files)
        return r.json()

@router.get("/era/dashboard")
async def era_dashboard():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/era/dashboard")
        return r.json()


# ============================================================
# REAL-TIME CLAIM STATUS TRACKER
# ============================================================

@router.get("/claim/status")
async def claim_status(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claim/status?claim_id={claim_id}")
        return r.json()

@router.get("/claim/status/refresh-all")
async def refresh_all_statuses():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claim/status/refresh-all")
        return r.json()


# ============================================================
# PATIENT LEDGER + AR DASHBOARD
# ============================================================

@router.get("/ledger")
async def patient_ledger(patient_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/ledger?patient_id={patient_id}")
        return r.json()

@router.get("/ar/dashboard")
async def ar_dashboard():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/ar/dashboard")
        return r.json()


# ============================================================
# PATIENT COMMUNICATION CENTER
# ============================================================

@router.post("/communication/send")
async def send_message(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/communication/send", json=payload)
        return r.json()

@router.get("/communication/history")
async def message_history(patient_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/communication/history?patient_id={patient_id}")
        return r.json()

@router.post("/communication/bulk")
async def bulk_messages(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/communication/bulk", json=payload)
        return r.json()


# ============================================================
# INSURANCE ELIGIBILITY
# ============================================================

@router.post("/eligibility/check")
async def eligibility_check(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/eligibility/check", json=payload)
        return r.json()

@router.get("/eligibility/bulk")
async def eligibility_bulk():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/eligibility/bulk")
        return r.json()

@router.get("/eligibility/history")
async def eligibility_history(patient_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/eligibility/history?patient_id={patient_id}")
        return r.json()


# ============================================================
# TREATMENT PLAN OPTIMIZER
# ============================================================

@router.post("/treatment/optimize")
async def treatment_optimize(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/treatment/optimize", json=payload)
        return r.json()

@router.get("/treatment/case-acceptance")
async def case_acceptance():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/treatment/case-acceptance")
        return r.json()


# ============================================================
# CLINICAL NOTES
# ============================================================

@router.post("/clinical/generate")
async def clinical_generate(payload: Dict[str, Any]):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{BASE_URL}/clinical/generate", json=payload)
        return r.json()

@router.get("/clinical/history")
async def clinical_history(patient_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/clinical/history?patient_id={patient_id}")
        return r.json()

@router.get("/clinical/bulk-generate")
async def clinical_bulk():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/clinical/bulk-generate")
        return r.json()


# ============================================================
# UNIFIED PATIENT PROFILE
# ============================================================

@router.get("/patient/profile")
async def patient_profile(patient_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/patient/profile?patient_id={patient_id}")
        return r.json()


# ============================================================
# UNIFIED CLAIM WORKSPACE
# ============================================================

@router.get("/claim/workspace")
async def claim_workspace(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claim/workspace?claim_id={claim_id}")
        return r.json()

@router.get("/claim/attachments")
async def claim_attachments(claim_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/claim/attachments?claim_id={claim_id}")
        return r.json()


# ============================================================
# GLOBAL SEARCH ENGINE
# ============================================================

@router.get("/search")
async def global_search(q: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/search?q={q}")
        return r.json()
