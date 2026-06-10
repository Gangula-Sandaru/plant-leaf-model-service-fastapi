# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()
MODEL_PATH = os.getenv("MODEL_PATH", "saved_models/training_model.h5")
DETECTOR_PATH = os.getenv("DETECTOR_PATH", "saved_models/rice_leaf_detector.h5")
DEBUG = os.getenv("DEBUG", "True") == "True"
