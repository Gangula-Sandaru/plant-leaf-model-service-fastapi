# app/schemas/leaf_schema.py

from pydantic import BaseModel
from typing import List, Optional


class PredictionItem(BaseModel):
    species: Optional[str] = None
    confidence: Optional[float] = None
    recommendation: Optional[dict] = None
    predict: bool


class PredictionResponse(BaseModel):
    predictions: List[PredictionItem]
