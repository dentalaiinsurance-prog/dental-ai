import os
import json
import shutil
from datetime import datetime
from typing import Dict, Any, List

REGISTRY_DIR = "model_registry"
ACTIVE_MODEL_FILE = os.path.join(REGISTRY_DIR, "active_model.json")


def ensure_registry_dir():
    os.makedirs(REGISTRY_DIR, exist_ok=True)


def list_models() -> List[Dict[str, Any]]:
    """
    Returns metadata for all registered models.
    """
    ensure_registry_dir()

    models = []
    for folder in os.listdir(REGISTRY_DIR):
        path = os.path.join(REGISTRY_DIR, folder)
        meta_path = os.path.join(path, "metadata.json")

        if os.path.isdir(path) and os.path.exists(meta_path):
            try:
                with open(meta_path, "r") as f:
                    models.append(json.loads(f.read()))
            except:
                continue

    return models


def get_active_model() -> Dict[str, Any] | None:
    """
    Returns metadata of the currently active model.
    """
    ensure_registry_dir()

    if not os.path.exists(ACTIVE_MODEL_FILE):
        return None

    try:
        with open(ACTIVE_MODEL_FILE, "r") as f:
            return json.loads(f.read())
    except:
        return None


def register_model(model_path: str, training_info: Dict[str, Any]) -> Dict[str, Any]:
    """
    Registers a trained model into the registry.
    Copies the model file and writes metadata.
    """

    ensure_registry_dir()

    version = int(datetime.now().timestamp())
    model_dir = os.path.join(REGISTRY_DIR, f"model_{version}")
    os.makedirs(model_dir, exist_ok=True)

    # Copy model file
    dest_model_path = os.path.join(model_dir, "model.pkl")
    shutil.copyfile(model_path, dest_model_path)

    metadata = {
        "version": version,
        "created_at": datetime.now().isoformat(),
        "model_path": dest_model_path,
        "training_info": training_info,
        "active": False
    }

    with open(os.path.join(model_dir, "metadata.json"), "w") as f:
        f.write(json.dumps(metadata, indent=2))

    return {
        "message": "Model registered.",
        "metadata": metadata
    }


def activate_model(version: int) -> Dict[str, Any]:
    """
    Sets a model as the active model.
    """

    ensure_registry_dir()

    model_dir = os.path.join(REGISTRY_DIR, f"model_{version}")
    meta_path = os.path.join(model_dir, "metadata.json")

    if not os.path.exists(meta_path):
        return {"error": "Model version not found."}

    with open(meta_path, "r") as f:
        metadata = json.loads(f.read())

    # Update active flag
    metadata["active"] = True

    # Save active model pointer
    with open(ACTIVE_MODEL_FILE, "w") as f:
        f.write(json.dumps(metadata, indent=2))

    return {
        "message": "Model activated.",
        "active_model": metadata
    }


def delete_model(version: int) -> Dict[str, Any]:
    """
    Deletes a model from the registry.
    """

    ensure_registry_dir()

    model_dir = os.path.join(REGISTRY_DIR, f"model_{version}")

    if not os.path.exists(model_dir):
        return {"error": "Model version not found."}

    shutil.rmtree(model_dir)

    # If deleted model was active, remove pointer
    active = get_active_model()
    if active and active.get("version") == version:
        if os.path.exists(ACTIVE_MODEL_FILE):
            os.remove(ACTIVE_MODEL_FILE)

    return {"message": "Model deleted.", "version": version}
