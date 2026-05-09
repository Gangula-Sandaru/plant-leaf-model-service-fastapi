import numpy as np
import tensorflow as tf
from app.models.plant_model import load_model_once, data_preprocessing
from app.utils.gradcam import get_gradcam_heatmap, create_gradcam_image_base64
import traceback
import cv2

def test():
    print("Loading model...")
    model = load_model_once()
    print("Model loaded.")
    
    img = np.zeros((128, 128, 3), dtype=np.uint8)
    _, buffer = cv2.imencode('.jpg', img)
    img_bytes = buffer.tobytes()

    input_arr = data_preprocessing(img_bytes)
    
    try:
        heatmap = get_gradcam_heatmap(input_arr, model, pred_index=0)
        print("Heatmap shape:", heatmap.shape)
        img_b64 = create_gradcam_image_base64(img_bytes, heatmap)
        print("Base64 length:", len(img_b64))
    except Exception as e:
        traceback.print_exc()

if __name__ == "__main__":
    test()
