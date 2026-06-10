# app/schemas/leaf_schema.py

from pydantic import BaseModel
from typing import List, Optional


class PredictionItem(BaseModel):
    species: Optional[str] = None
    confidence: Optional[float] = None
    recommendation: Optional[dict] = None

    heatmap_image: Optional[str] = None

    predict: bool
    message: Optional[str] = None


class PredictionResponse(BaseModel):
    predictions: List[PredictionItem]
