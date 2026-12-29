---
title: Plant Leaf Disease API
emoji: 🌿
colorFrom: green
colorTo: blue
sdk: docker
app_file: app.main.py
pinned: false
---

# Rice Leaf Disease Detection API

A production-ready **FastAPI** microservice for automated **rice leaf validation, disease classification, Grad-CAM visual explainability, and treatment recommendations**. Designed for containerized deployment on **Hugging Face Spaces** via Docker and GitHub Actions.

---

## Features

- **Two-Stage Inference Pipeline**:
  1. **Rice Leaf Detector** (`rice_leaf_detector.h5`): Validates whether the uploaded image is actually a rice leaf before running classification.
  2. **Disease Classifier** (`training_model.h5`): Classifies validated rice leaf images across **8 categories** (7 diseases + healthy).
- **Grad-CAM Explainability**: Automatically generates a heatmap overlay highlighting the regions driving the model's prediction, with red contour markers around highly activated areas, returned as a base64-encoded JPEG data URI.
- **Structured Treatment Recommendations**: Returns actionable, categorized guidance (`organic`, `chemical`, `physical`, and `guidelines`) for every supported class.
- **Lazy Singleton Model Loading**: Models are loaded once into memory on first request with TensorFlow GPU memory growth enabled when a GPU is available.
- **Containerized & CI/CD Ready**: Includes a `Dockerfile` configured for Hugging Face Spaces (port `7860`) and a GitHub Actions workflow for automated deployment with Git LFS support.

---

## Architecture & Request Flow

```mermaid
flowchart LR
    A[Client Image Upload] --> B["POST /predict"]
    B --> C["Rice Leaf Detector<br/>(128x128, /255.0)"]
    C -->|prob < 0.5| D["Return predict=false<br/>(Not a rice leaf)"]
    C -->|prob >= 0.5| E["Disease Classifier<br/>(128x128)"]
    E --> F[Predicted Class & Confidence]
    E --> G["Grad-CAM Heatmap<br/>(Last Conv2D Layer)"]
    F --> H[Structured Recommendations]
    F --> I[JSON Response]
    G --> I
    H --> I
```

---

## Supported Classes

| # | Class Name | Description |
|---|------------|-------------|
| 1 | `Bacterial Leaf Blight` | Bacterial infection affecting leaf edges and tips |
| 2 | `Brown Spot` | Fungal disease causing brown lesions on leaves |
| 3 | `Healthy Rice Leaf` | No disease detected; preventive care returned |
| 4 | `Leaf Blast` | Fungal blast lesions (common in high humidity) |
| 5 | `Leaf scald` | Fungal disease causing zonate, scalded lesions |
| 6 | `Narrow Brown Leaf Spot` | Narrow, linear brown spots on foliage |
| 7 | `Rice Hispa` | Insect pest damage on rice leaves |
| 8 | `Sheath Blight` | Fungal blight typically affecting lower canopy |

---

## Project Structure

```text
plant-leaf-model-service-fastapi/
├── .github/
│   └── workflows/
│       └── deploy.yml              # Auto-deploy to Hugging Face Spaces (Git LFS)
├── app/
│   ├── api/
│   │   └── routes.py               # FastAPI routes (/, /hello/{name}, /predict)
│   ├── models/
│   │   └── plant_model.py          # Singleton loaders & image preprocessing
│   ├── schemas/
│   │   └── leaf_schema.py          # Pydantic response models
│   ├── services/
│   │   └── prediction_service.py   # Two-stage prediction & Grad-CAM orchestration
│   ├── utils/
│   │   ├── gradcam.py              # Grad-CAM heatmap & contour overlay generator
│   │   └── helpers.py              # Class labels & treatment recommendations
│   ├── config.py                   # Environment variable configuration
│   └── main.py                     # FastAPI application entry point
├── saved_models/
│   ├── rice_leaf_detector.h5       # Stage 1 binary detector model (Git LFS)
│   └── training_model.h5           # Stage 2 disease classifier model (Git LFS)
├── .gitattributes                  # Git LFS tracking rules for *.h5 models
├── Dockerfile                      # Container build (Python 3.10, port 7860)
├── requirements.txt                # Pinned Python dependencies
├── test_gradcam.py                 # Smoke test for Grad-CAM generation
└── test_main.http                  # Sample HTTP requests
```

---

## Configuration

Environment variables are loaded automatically from a `.env` file via `python-dotenv` (see [app/config.py](app/config.py)):

| Variable | Default | Description |
|----------|---------|-------------|
| `MODEL_PATH` | `saved_models/training_model.h5` | Path to the disease classification `.h5` model |
| `DETECTOR_PATH` | `saved_models/rice_leaf_detector.h5` | Path to the rice leaf binary detector `.h5` model |
| `DEBUG` | `True` | Enable debug mode (`"True"` / `"False"`) |

---

## Getting Started

### Prerequisites

- **Python 3.10+**
- **Git LFS** (required to pull the `.h5` model weights from `saved_models/`)
- **Docker** (optional, for containerized execution)

### Local Installation

1. **Clone the repository and pull LFS model files**
   ```bash
   git clone <repository-url>
   cd plant-leaf-model-service-fastapi
   git lfs pull
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # Linux / macOS
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install --no-cache-dir -r requirements.txt
   ```

4. **Run the API server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Explore interactive API documentation**
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

### Running with Docker

```bash
# Build the image
docker build -t plant-leaf-api .

# Run the container (exposes port 7860)
docker run -p 7860:7860 plant-leaf-api
```

---

## API Reference

### `GET /`
Health/welcome endpoint.

```json
{
  "message": "Hello from Plant Leaf Classification Service"
}
```

### `GET /hello/{name}`
Simple greeting check endpoint.

```json
{
  "message": "Hello User"
}
```

### `POST /predict`
Accepts a leaf image as `multipart/form-data` with field name `file`.

**Example Request (`curl`)**:
```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "accept: application/json" \
  -F "file=@path/to/rice_leaf.jpg"
```

**Success Response (Rice Leaf Detected)**:
```json
{
  "predictions": {
    "species": "Brown Spot",
    "confidence": 0.9421,
    "recommendation": {
      "organic": [
        "Apply well-rotted compost",
        "Use balanced organic fertilization",
        "Remove infected plant residues after harvest"
      ],
      "chemical": [
        "Mancozeb 30g per 16L water",
        "Zinc Sulfate 15g to improve plant resistance",
        "Carbendazim spray for severe cases"
      ],
      "physical": [
        "Improve soil drainage",
        "Avoid overcrowding of plants",
        "Burn or remove infected debris"
      ],
      "guidelines": [
        "Apply fertilizer in balanced doses",
        "Monitor field after rainfall",
        "Spray early when first spots appear"
      ]
    },
    "heatmap_image": "data:image/jpeg;base64,/9j/4AAQSkZJRg...",
    "predict": true,
    "message": null
  }
}
```

**Rejection Response (Not a Rice Leaf, `detector_prob < 0.5`)**:
```json
{
  "predictions": {
    "species": null,
    "confidence": null,
    "recommendation": null,
    "heatmap_image": null,
    "predict": false,
    "message": "this is not a rice leaf upload rice leaf"
  }
}
```

> **Note**: `predict` is `true` only when the image passes the rice leaf detector (`>= 0.5`) **and** the disease classifier confidence is greater than `0.5`. If Grad-CAM generation encounters an error, `heatmap_image` gracefully falls back to `null`.

---

## Testing

- **Grad-CAM smoke test**:
  ```bash
  python test_gradcam.py
  ```
- **HTTP client tests**: Use [test_main.http](test_main.http) in VS Code (REST Client) or PyCharm/IntelliJ to verify the `GET` endpoints.

---

## Deployment (CI/CD)

Pushes to the `main` branch automatically trigger [.github/workflows/deploy.yml](.github/workflows/deploy.yml), which:

1. Checks out the repository with full Git history (`fetch-depth: 0`) and **Git LFS** enabled.
2. Force-pushes the repository to the Hugging Face Space (`gangulasandaru/plant-leaf-api`).

To configure deployment in a fork or new environment, add a `HF_TOKEN` secret (with write access) under **GitHub Repository Settings → Secrets and variables → Actions**.

---

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) 0.135.1, [Uvicorn](https://www.uvicorn.org/) 0.41.0, [Pydantic](https://docs.pydantic.dev/) 2.12.5
- **Deep Learning**: [TensorFlow](https://www.tensorflow.org/) 2.21.0, [Keras](https://keras.io/) 3.12.1
- **Image Processing**: OpenCV (`opencv-python-headless` 4.10.0.84), Pillow 12.1.1, NumPy 2.2.6
- **Infrastructure**: Docker (`python:3.10`), Git LFS, GitHub Actions, Hugging Face Spaces
