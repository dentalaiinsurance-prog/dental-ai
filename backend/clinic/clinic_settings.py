from typing import Dict, Any

# ============================================================
# CLINIC SETTINGS STORE (IN-MEMORY FOR NOW)
# ============================================================

class ClinicSettingsStore:
    """
    Stores plugin and pack settings per clinic.
    In production, this becomes a database table.
    """

    def __init__(self):
        self.clinics: Dict[str, Dict[str, Any]] = {}

    def ensure_clinic(self, clinic_id: str):
        if clinic_id not in self.clinics:
            self.clinics[clinic_id] = {
                "plugins": {},
                "packs": {}
            }

    # ------------------------------------------------------------
    # PLUGIN SETTINGS
    # ------------------------------------------------------------
    def set_plugin(self, clinic_id: str, plugin_name: str, enabled: bool):
        self.ensure_clinic(clinic_id)
        self.clinics[clinic_id]["plugins"][plugin_name] = enabled

    def get_plugins(self, clinic_id: str):
        self.ensure_clinic(clinic_id)
        return self.clinics[clinic_id]["plugins"]

    # ------------------------------------------------------------
    # PACK SETTINGS
    # ------------------------------------------------------------
    def set_pack(self, clinic_id: str, pack_id: str, enabled: bool):
        self.ensure_clinic(clinic_id)
        self.clinics[clinic_id]["packs"][pack_id] = enabled

    def get_packs(self, clinic_id: str):
        self.ensure_clinic(clinic_id)
        return self.clinics[clinic_id]["packs"]

    # ------------------------------------------------------------
    # FULL SETTINGS
    # ------------------------------------------------------------
    def get_clinic_settings(self, clinic_id: str):
        self.ensure_clinic(clinic_id)
        return self.clinics[clinic_id]


# ============================================================
# SINGLETON INSTANCE
# ============================================================

clinic_settings_store = ClinicSettingsStore()
