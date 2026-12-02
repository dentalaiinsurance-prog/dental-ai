import random
from schemas.ml import ModelInfo
from services.model_registry import save_model

class FakeMLModel:
    def __init__(self, weights):
        self.weights = weights

    def predict(self, x):
        return sum(self.weights) * 0.1

def train_denial_prediction_model():
    # Fake training logic
    weights = [random.random() for _ in range(10)]
    model = FakeMLModel(weights)

    # Fake accuracy
    accuracy = round(random.uniform(0.70, 0.95), 3)

    # Save model
    model_info = save_model(
        model=model,
        model_name="denial_prediction",
        version="v1",
        accuracy=accuracy
    )

    return model_info
