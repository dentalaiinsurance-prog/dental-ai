from fastapi import APIRouter
from rules_model import get_all_rules, save_all_rules
from rules_versioning import save_version, list_versions, load_version

router = APIRouter()


@router.get("/rules/version/list")
def version_list():
    return {"versions": list_versions()}


@router.post("/rules/version/save")
def version_save():
    rules = get_all_rules()
    ts = save_version(rules)
    return {"status": "ok", "timestamp": ts}


@router.post("/rules/version/restore/{timestamp}")
def version_restore(timestamp: int):
    data = load_version(timestamp)
    if not data:
        return {"error": "Version not found"}

    save_all_rules(data["rules"])
    return {"status": "ok", "restored_timestamp": timestamp}
