from fastapi import APIRouter, UploadFile, File
import json
from rules_model import get_all_rules, save_all_rules

router = APIRouter()


@router.get("/rules/export")
def export_rules():
    """Return all rules as JSON."""
    return {"rules": get_all_rules()}


@router.post("/rules/import")
async def import_rules(file: UploadFile = File(...)):
    """Import rules from uploaded JSON file."""
    try:
        content = await file.read()
        data = json.loads(content)

        if "rules" not in data or not isinstance(data["rules"], list):
            return {"error": "Invalid rule file format"}

        save_all_rules(data["rules"])
        return {"status": "ok", "count": len(data["rules"])}

    except Exception as e:
        return {"error": str(e)}
