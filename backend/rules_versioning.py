import os
import json
import time
from typing import Dict, Any, List

HISTORY_DIR = "rules/history"
os.makedirs(HISTORY_DIR, exist_ok=True)


def save_version(rules: List[Dict[str, Any]]):
    """Save a snapshot of the current rules."""
    timestamp = int(time.time())
    version_file = os.path.join(HISTORY_DIR, f"rules_{timestamp}.json")

    with open(version_file, "w") as f:
        json.dump({"timestamp": timestamp, "rules": rules}, f, indent=2)

    return timestamp


def list_versions() -> List[Dict[str, Any]]:
    """Return all saved versions."""
    versions = []
    for filename in os.listdir(HISTORY_DIR):
        if filename.endswith(".json"):
            path = os.path.join(HISTORY_DIR, filename)
            with open(path, "r") as f:
                versions.append(json.load(f))
    versions.sort(key=lambda v: v["timestamp"], reverse=True)
    return versions


def load_version(timestamp: int) -> Dict[str, Any] | None:
    """Load a specific version."""
    path = os.path.join(HISTORY_DIR, f"rules_{timestamp}.json")
    if not os.path.exists(path):
        return None
    with open(path, "r") as f:
        return json.load(f)
