from fastapi import APIRouter
from services.claim_exporter import generate_837d_export

router = APIRouter()

@router.post("/export")
async def export_837d(claim_json: dict, output_name: str = "claim_837d.txt"):
    try:
        output_path = generate_837d_export(claim_json, output_name)
        return {
            "success": True,
            "output_path": output_path
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
