from fastapi import APIRouter, UploadFile, File
from services.treatment_full_pipeline_service import full_pipeline
from services.pms_export_service import export_to_all_pms
from schemas.treatment_plan_schema import TreatmentPlanResponse

router = APIRouter(
    prefix="/treatment",
    tags=["Treatment"]
)

@router.post("/analyze", response_model=TreatmentPlanResponse)
async def analyze_treatment(
    image: UploadFile = File(...),
    software: str = "Universal"
):
    """
    Main endpoint:
    - Accepts an uploaded image
    - Runs full AI pipeline
    - Generates narrative
    - Generates PMS export payloads
    """

    # Read image bytes
    image_bytes = await image.read()

    # Example fee schedule (replace with DB later)
    fee_schedule = {
        "D2391": 180,
        "D2392": 250,
        "D2393": 310,
        "D2394": 380,
        "D2750": 1200,
        "D9972": 60,
        "D6010": 2500,
        "D9999": 0
    }

    # Example insurance coverage (replace with DB later)
    insurance_plan = {
        "D2391": 80,
        "D2392": 80,
        "D2393": 80,
        "D2394": 80,
        "D2750": 50,
        "D9972": 0,
        "D6010": 40,
        "D9999": 0
    }

    # Run full AI pipeline
    plan = full_pipeline(image_bytes, fee_schedule, insurance_plan, software)

    # Generate PMS export formats
    pms_payload = export_to_all_pms(plan)

    # Return combined response
    return {
        "pipeline": plan,
        "pms_export": pms_payload
    }
