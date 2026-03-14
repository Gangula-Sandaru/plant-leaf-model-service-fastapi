# app/api/routes.py

from fastapi import APIRouter, UploadFile, File

from app.services.prediction_service import predict_disease

router = APIRouter()


@router.get("/")
async def root():
    return {"message": "Hello from Plant Leaf Classification Service"}


@router.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@router.post("/predict")
async def predict_leaf(file: UploadFile = File(...)):
    preds = predict_disease(file)
    return {"predictions": preds}
