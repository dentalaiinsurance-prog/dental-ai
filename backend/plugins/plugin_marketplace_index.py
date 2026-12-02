import os
import importlib
from typing import Dict, Any, List


# ============================================================
# MARKETPLACE INDEX
# ============================================================

class PluginMarketplaceIndex:
    """
    Builds a marketplace-style index of all installed plugins.
    Includes metadata, capabilities, and enable/disable flags.
    """

    def __init__(self, plugin_dir: str = "plugins"):
        self.plugin_dir = plugin_dir
        self.index: Dict[str, Any] = {}

    # ------------------------------------------------------------
    # SCAN PLUGINS
    # ------------------------------------------------------------
    def scan_plugins(self) -> None:
        """
        Scans the plugin directory and builds metadata entries.
        """

        for filename in os.listdir(self.plugin_dir):
            if not filename.endswith(".py"):
                continue

            module_name = filename[:-3]
            module_path = f"{self.plugin_dir}.{module_name}"

            try:
                module = importlib.import_module(module_path)
            except Exception:
                continue

            # Extract metadata if provided
            metadata = getattr(module, "PLUGIN_METADATA", None)

            # Default metadata
            if metadata is None:
                metadata = {
                    "name": module_name,
                    "description": "No description provided",
                    "enabled": True,
                    "claim_steps": [],
                    "patient_steps": [],
                }

            # Add to index
            self.index[module_name] = metadata

    # ------------------------------------------------------------
    # GET MARKETPLACE INDEX
    # ------------------------------------------------------------
    def get_index(self) -> Dict[str, Any]:
        """
        Returns the full marketplace index.
        """
        return self.index

    # ------------------------------------------------------------
    # ENABLE / DISABLE PLUGINS
    # ------------------------------------------------------------
    def set_enabled(self, plugin_name: str, enabled: bool) -> bool:
        """
        Enables or disables a plugin.
        """
        if plugin_name not in self.index:
            return False

        self.index[plugin_name]["enabled"] = enabled
        return True


# ============================================================
# SINGLETON INSTANCE
# ============================================================

marketplace_index = PluginMarketplaceIndex()
marketplace_index.scan_plugins()
