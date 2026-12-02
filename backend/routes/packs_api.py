from fastapi import APIRouter, HTTPException
from plugins.automation_packs import AUTOMATION_PACKS
from plugins.plugin_marketplace_index import marketplace_index

router = APIRouter(prefix="/packs", tags=["Automation Packs"])


# ============================================================
# LIST PACKS
# ============================================================

@router.get("/list")
def list_packs():
    return {
        "status": "success",
        "packs": AUTOMATION_PACKS
    }


# ============================================================
# ENABLE PACK
# ============================================================

@router.post("/enable/{pack_id}")
def enable_pack(pack_id: str):
    if pack_id not in AUTOMATION_PACKS:
        raise HTTPException(status_code=404, detail="Pack not found")

    plugins = AUTOMATION_PACKS[pack_id]["plugins"]

    for plugin in plugins:
        marketplace_index.set_enabled(plugin, True)

    return {
        "status": "success",
        "message": f"{AUTOMATION_PACKS[pack_id]['name']} enabled",
        "plugins_enabled": plugins
    }


# ============================================================
# DISABLE PACK
# ============================================================

@router.post("/disable/{pack_id}")
def disable_pack(pack_id: str):
    if pack_id not in AUTOMATION_PACKS:
        raise HTTPException(status_code=404, detail="Pack not found")

    plugins = AUTOMATION_PACKS[pack_id]["plugins"]

    for plugin in plugins:
        marketplace_index.set_enabled(plugin, False)

    return {
        "status": "success",
        "message": f"{AUTOMATION_PACKS[pack_id]['name']} disabled",
        "plugins_disabled": plugins
    }
