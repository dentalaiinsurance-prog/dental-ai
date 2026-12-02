import streamlit as st
import requests

API_BASE = "http://localhost:8000/clinic"

# ============================================================
# LOAD SETTINGS
# ============================================================

def load_settings(clinic_id: str):
    try:
        response = requests.get(f"{API_BASE}/{clinic_id}/settings")
        return response.json().get("settings", {})
    except Exception:
        return {}


# ============================================================
# UPDATE PLUGIN
# ============================================================

def update_plugin(clinic_id: str, plugin_name: str, enabled: bool):
    requests.post(f"{API_BASE}/{clinic_id}/plugin/{plugin_name}/{enabled}")


# ============================================================
# UPDATE PACK
# ============================================================

def update_pack(clinic_id: str, pack_id: str, enabled: bool):
    requests.post(f"{API_BASE}/{clinic_id}/pack/{pack_id}/{enabled}")


# ============================================================
# PAGE UI
# ============================================================

st.title("🏥 Clinic Automation Settings")

clinic_id = st.text_input("Clinic ID", "clinic_001")

if clinic_id:
    settings = load_settings(clinic_id)

    st.subheader("🔌 Plugin Settings")
    for plugin, enabled in settings.get("plugins", {}).items():
        new_state = st.toggle(plugin, value=enabled)
        if new_state != enabled:
            update_plugin(clinic_id, plugin, new_state)
            st.success(f"{plugin} updated")

    st.subheader("📦 Pack Settings")
    for pack, enabled in settings.get("packs", {}).items():
        new_state = st.toggle(pack, value=enabled)
        if new_state != enabled:
            update_pack(clinic_id, pack, new_state)
            st.success(f"{pack} updated")
