from fastapi import APIRouter, HTTPException
from clinic.clinic_settings import clinic_settings_store

router = APIRouter(prefix="/clinic", tags=["Clinic Settings"])


# ============================================================
# GET CLINIC SETTINGS
# ============================================================

@router.get("/{clinic_id}/settings")
def get_settings(clinic_id: str):
    return {
        "status": "success",
        "settings": clinic_settings_store.get_clinic_settings(clinic_id)
    }


# ============================================================
# SET PLUGIN FOR CLINIC
# ============================================================

@router.post("/{clinic_id}/plugin/{plugin_name}/{enabled}")
def set_plugin(clinic_id: str, plugin_name: str, enabled: bool):
    clinic_settings_store.set_plugin(clinic_id, plugin_name, enabled)
    return {
        "status": "success",
        "message": f"Plugin {plugin_name} set to {enabled} for clinic {clinic_id}"
    }


# ============================================================
# SET PACK FOR CLINIC
# ============================================================

@router.post("/{clinic_id}/pack/{pack_id}/{enabled}")
def set_pack(clinic_id: str, pack_id: str, enabled: bool):
    clinic_settings_store.set_pack(clinic_id, pack_id, enabled)
    return {
        "status": "success",
        "message": f"Pack {pack_id} set to {enabled} for clinic {clinic_id}"
    }
