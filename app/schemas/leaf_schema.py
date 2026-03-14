# app/schemas/leaf_schema.py

from pydantic import BaseModel
from typing import List


class PredictionItem(BaseModel):
    species: str
    confidence: float
    recommendation: str


class PredictionResponse(BaseModel):
    predictions: List[PredictionItem]
