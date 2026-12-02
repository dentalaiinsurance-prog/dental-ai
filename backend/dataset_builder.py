import os
import json
from datetime import datetime
from typing import List, Dict, Any

from ml_training import (
    extract_features_for_training,
    features_to_vector
)

DATASET_DIR = "datasets"
DATASET_FILE = os.path.join(DATASET_DIR, "training_dataset.jsonl")
VERSION_FILE = os.path.join(DATASET_DIR, "version.txt")


def ensure_dataset_dir():
    os.makedirs(DATASET_DIR, exist_ok=True)


def get_dataset_version() -> int:
    """
    Reads the current dataset version.
    If none exists, version = 1.
    """
    if not os.path.exists(VERSION_FILE):
        return 1
    try:
        with open(VERSION_FILE, "r") as f:
            return int(f.read().strip())
    except:
        return 1


def bump_dataset_version() -> int:
    """
    Increments dataset version and writes it.
    """
    version = get_dataset_version() + 1
    with open(VERSION_FILE, "w") as f:
        f.write(str(version))
    return version


def add_training_sample(
    claim: Dict[str, Any],
    rules: List[Dict[str, Any]],
    underpayments: List[Dict[str, Any]],
    label: int
) -> Dict[str, Any]:
    """
    Adds a single training sample to the dataset.
    label: 1 = denied, 0 = paid/accepted
    """

    ensure_dataset_dir()

    # Extract ML features
    features = extract_features_for_training(claim, rules, underpayments)
    vector = features_to_vector(features)

    sample = {
        "timestamp": datetime.now().isoformat(),
        "version": get_dataset_version(),
        "claim": claim,
        "rules": rules,
        "underpayments": underpayments,
        "features": features,
        "vector": vector,
        "label": label
    }

    # Append to JSONL dataset
    with open(DATASET_FILE, "a") as f:
        f.write(json.dumps(sample) + "\n")

    return {
        "message": "Training sample added.",
        "version": sample["version"],
        "sample": sample
    }


def load_dataset() -> List[Dict[str, Any]]:
    """
    Loads the entire dataset from JSONL.
    """
    ensure_dataset_dir()

    if not os.path.exists(DATASET_FILE):
        return []

    samples = []
    with open(DATASET_FILE, "r") as f:
        for line in f:
            try:
                samples.append(json.loads(line))
            except:
                continue

    return samples


def export_dataset() -> Dict[str, Any]:
    """
    Returns the full dataset and metadata.
    """
    samples = load_dataset()
    version = get_dataset_version()

    return {
        "version": version,
        "count": len(samples),
        "samples": samples
    }


def clear_dataset() -> Dict[str, Any]:
    """
    Deletes dataset and resets version.
    """
    ensure_dataset_dir()

    if os.path.exists(DATASET_FILE):
        os.remove(DATASET_FILE)

    with open(VERSION_FILE, "w") as f:
        f.write("1")

    return {
        "message": "Dataset cleared.",
        "version": 1
    }
