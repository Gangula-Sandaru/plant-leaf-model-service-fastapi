# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()
MODEL_PATH = os.getenv("MODEL_PATH", "saved_models/training_model.h5")
DEBUG = os.getenv("DEBUG", "True") == "True"
