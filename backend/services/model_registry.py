import os
import pickle
from schemas.ml import ModelInfo

REGISTRY_DIR = "model_registry"

if not os.path.exists(REGISTRY_DIR):
    os.makedirs(REGISTRY_DIR)

def save_model(model, model_name: str, version: str, accuracy: float):
    path = f"{REGISTRY_DIR}/{model_name}_{version}.pkl"
    with open(path, "wb") as f:
        pickle.dump(model, f)

    return ModelInfo(
        model_name=model_name,
        version=version,
        accuracy=accuracy,
        path=path
    )

def load_model(model_name: str, version: str):
    path = f"{REGISTRY_DIR}/{model_name}_{version}.pkl"
    if not os.path.exists(path):
        return None

    with open(path, "rb") as f:
        model = pickle.load(f)

    return model
