import os
import importlib.util
from typing import Any
from logging_config import get_logger
from pipeline_registry import pipeline_registry

logger = get_logger("plugin_loader")


PLUGIN_DIR = os.getenv("PLUGIN_DIR", "plugins")


class PluginLoader:
    """
    Loads Python plugin modules from /plugins directory.
    Each plugin can register claim/patient pipeline steps dynamically.
    """

    def __init__(self, plugin_dir: str = PLUGIN_DIR):
        self.plugin_dir = plugin_dir
        os.makedirs(self.plugin_dir, exist_ok=True)

    # ============================================================
    # LOAD ALL PLUGINS
    # ============================================================

    def load_plugins(self):
        logger.info({
            "event": "plugin_scan",
            "directory": self.plugin_dir,
            "message": "Scanning for plugins",
        })

        for filename in os.listdir(self.plugin_dir):
            if not filename.endswith(".py"):
                continue

            path = os.path.join(self.plugin_dir, filename)
            self.load_plugin(path)

    # ============================================================
    # LOAD SINGLE PLUGIN FILE
    # ============================================================

    def load_plugin(self, filepath: str):
        module_name = os.path.splitext(os.path.basename(filepath))[0]

        logger.info({
            "event": "plugin_load",
            "file": filepath,
            "module": module_name,
            "message": "Loading plugin",
        })

        try:
            spec = importlib.util.spec_from_file_location(module_name, filepath)
            module = importlib.util.module_from_spec(spec)

            if spec and spec.loader:
                spec.loader.exec_module(module)

            # ============================================================
            # AUTO‑REGISTER PIPELINE STEPS
            # ============================================================

            if hasattr(module, "register"):
                module.register(pipeline_registry)

                logger.info({
                    "event": "plugin_register",
                    "module": module_name,
                    "message": "Plugin registered successfully",
                })
            else:
                logger.warning({
                    "event": "plugin_missing_register",
                    "module": module_name,
                    "message": "Plugin has no register() function",
                })

        except Exception as exc:
            logger.error({
                "event": "plugin_error",
                "file": filepath,
                "module": module_name,
                "error": str(exc),
            })


# ============================================================
# GLOBAL LOADER INSTANCE
# ============================================================

plugin_loader = PluginLoader()
