from typing import Dict, Any, List
from clinic.clinic_settings import clinic_settings_store
from plugins.plugin_marketplace_index import marketplace_index
from plugins.automation_packs import AUTOMATION_PACKS
from pipeline.registry import pipeline_registry


class AutomationEngineRouter:
    """
    Determines which automation steps should run for a given clinic and claim.
    """

    def __init__(self):
        pass

    # ------------------------------------------------------------
    # BUILD ACTIVE AUTOMATION PROFILE
    # ------------------------------------------------------------
    def build_profile(self, clinic_id: str) -> Dict[str, Any]:
        settings = clinic_settings_store.get_clinic_settings(clinic_id)

        enabled_plugins = []
        enabled_packs = []

        # Packs
        for pack_id, enabled in settings.get("packs", {}).items():
            if enabled:
                enabled_packs.append(pack_id)

        # Plugins
        for plugin_name, enabled in settings.get("plugins", {}).items():
            if enabled:
                enabled_plugins.append(plugin_name)

        # Merge pack plugins
        for pack_id in enabled_packs:
            pack_plugins = AUTOMATION_PACKS[pack_id]["plugins"]
            for p in pack_plugins:
                if p not in enabled_plugins:
                    enabled_plugins.append(p)

        # Build final profile
        return {
            "clinic_id": clinic_id,
            "enabled_plugins": enabled_plugins,
            "enabled_packs": enabled_packs,
        }

    # ------------------------------------------------------------
    # RUN AUTOMATION FOR CLAIM
    # ------------------------------------------------------------
    def run_claim_automation(self, clinic_id: str, claim_id: str) -> Dict[str, Any]:
        profile = self.build_profile(clinic_id)
        enabled_plugins = profile["enabled_plugins"]

        results = []

        for plugin_name in enabled_plugins:
            metadata = marketplace_index.get_index().get(plugin_name)
            if not metadata:
                continue

            claim_steps = metadata.get("claim_steps", [])

            for step_name in claim_steps:
                step_fn = pipeline_registry.get_claim_step(step_name)
                if step_fn:
                    result = step_fn(claim_id)
                    results.append(result)

        return {
            "status": "completed",
            "clinic_id": clinic_id,
            "claim_id": claim_id,
            "automation_profile": profile,
            "results": results,
        }


# Singleton
automation_engine_router = AutomationEngineRouter()
