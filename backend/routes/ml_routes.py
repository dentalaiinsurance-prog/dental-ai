from fastapi import APIRouter
from services.ml_training import train_denial_prediction_model
from services.model_registry import load_model

router = APIRouter(prefix="/ml", tags=["ml"])

@router.post("/train")
async def train_model():
    model_info = train_denial_prediction_model()
    return {
        "status": "ok",
        "model": model_info
    }

@router.get("/load/{model_name}/{version}")
async def load_model_route(model_name: str, version: str):
    model = load_model(model_name, version)
    if not model:
        return {"status": "not_found", "model_name": model_name, "version": version}

    return {"status": "ok", "message": "Model loaded successfully"}
