from pydantic import BaseModel

class ModelInfo(BaseModel):
    model_name: str
    version: str
    accuracy: float
    path: str
