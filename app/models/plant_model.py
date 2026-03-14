from io import BytesIO
import keras as k
import numpy as np
from app.config import MODEL_PATH
import tensorflow as tf

_model = None  # global variable to hold loaded model


def load_model_once():
    global _model
    if _model is None:
        # Check GPUs
        gpus = tf.config.list_physical_devices('GPU')

        if gpus:
            try:
                # Prevent TensorFlow from allocating all GPU memory
                for gpu in gpus:
                    tf.config.experimental.set_memory_growth(gpu, True)

                print(f"GPU detected: {gpus}")
            except RuntimeError as e:
                print(e)

        print(f"Loading model from {MODEL_PATH}")

        _model = k.models.load_model(MODEL_PATH)

        print("Model loaded successfully!")

    return _model


def data_preprocessing(img_bytes):
    image = k.preprocessing.image.load_img(BytesIO(img_bytes), target_size=(128, 128))
    input_arr = k.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr])
    return input_arr
