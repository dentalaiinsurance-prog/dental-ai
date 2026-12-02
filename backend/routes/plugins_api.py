from fastapi import APIRouter, HTTPException
from plugins.plugin_marketplace_index import marketplace_index

router = APIRouter(prefix="/plugins", tags=["Plugin Marketplace"])


# ============================================================
# LIST ALL PLUGINS
# ============================================================

@router.get("/list")
def list_plugins():
    """
    Returns the full marketplace index.
    """
    return {
        "status": "success",
        "plugins": marketplace_index.get_index()
    }


# ============================================================
# GET PLUGIN DETAILS
# ============================================================

@router.get("/details/{plugin_name}")
def plugin_details(plugin_name: str):
    """
    Returns metadata for a specific plugin.
    """
    index = marketplace_index.get_index()

    if plugin_name not in index:
        raise HTTPException(status_code=404, detail="Plugin not found")

    return {
        "status": "success",
        "plugin": index[plugin_name]
    }


# ============================================================
# ENABLE PLUGIN
# ============================================================

@router.post("/enable/{plugin_name}")
def enable_plugin(plugin_name: str):
    """
    Enables a plugin.
    """
    success = marketplace_index.set_enabled(plugin_name, True)

    if not success:
        raise HTTPException(status_code=404, detail="Plugin not found")

    return {
        "status": "success",
        "message": f"{plugin_name} enabled"
    }


# ============================================================
# DISABLE PLUGIN
# ============================================================

@router.post("/disable/{plugin_name}")
def disable_plugin(plugin_name: str):
    """
    Disables a plugin.
    """
    success = marketplace_index.set_enabled(plugin_name, False)

    if not success:
        raise HTTPException(status_code=404, detail="Plugin not found")

    return {
        "status": "success",
        "message": f"{plugin_name} disabled"
    }
