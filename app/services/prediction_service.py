from typing import Dict
import numpy as np
from ..models.plant_model import load_model_once, data_preprocessing
from ..schemas.leaf_schema import PredictionItem
from ..utils.helpers import class_names, recommendations


def predict_disease(image) -> dict[str, bool] | PredictionItem:
    img_bytes = image.file.read()

    input_arr = data_preprocessing(img_bytes)
    prediction = load_model_once().predict(input_arr)
    result_index = np.argmax(prediction)

    model_prediction = class_names[result_index]
    confidence = float(prediction[0][result_index])
    recommendation = solution(model_prediction)

    if confidence <= 0.5:
        return {"predict": False}

    return PredictionItem(
        species=model_prediction,
        confidence=confidence,
        recommendation=recommendation,
        predict=True
    )


def solution(model_prediction):
    return recommendations.get(model_prediction, "No recommendation available")
