from typing import Dict
import numpy as np
from ..models.plant_model import load_model_once, data_preprocessing, load_detector_once, detector_data_preprocessing
from ..schemas.leaf_schema import PredictionItem
from ..utils.helpers import class_names, recommendations
from ..utils.gradcam import get_gradcam_heatmap, create_gradcam_image_base64


def predict_disease(image) -> dict[str, bool] | PredictionItem:
    img_bytes = image.file.read()

    # Check if the image is a rice leaf
    detector_input = detector_data_preprocessing(img_bytes)
    detector_prediction = load_detector_once().predict(detector_input)
    detector_prob = float(detector_prediction[0][0])

    if detector_prob < 0.5:
        return PredictionItem(
            predict=False,
            message="this is not a rice leaf upload rice leaf"
        )

    input_arr = data_preprocessing(img_bytes)
    prediction = load_model_once().predict(input_arr)
    result_index = np.argmax(prediction)

    model_prediction = class_names[result_index]
    confidence = float(prediction[0][result_index])
    recommendation = solution(model_prediction)

    is_predict = confidence > 0.5
        

    model = load_model_once()
    try:
        heatmap = get_gradcam_heatmap(input_arr, model, pred_index=result_index)
        heatmap_image = create_gradcam_image_base64(img_bytes, heatmap)
    except Exception as e:
        print(f"Error generating Grad-CAM: {e}")
        heatmap_image = None

    return PredictionItem(
        species=model_prediction,
        confidence=confidence,
        recommendation=recommendation,
        heatmap_image=heatmap_image,
        predict=is_predict
    )


def solution(model_prediction):
    return recommendations.get(model_prediction, "No recommendation available")
