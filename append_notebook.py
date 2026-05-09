import requests
import cv2
import numpy as np
import base64
import matplotlib.pyplot as plt
import os

# Update this to match your FastAPI server URL if different
API_URL = "http://127.0.0.1:8000/predict"

def test_api_heatmap(img_path):
    if not os.path.exists(img_path):
        print(f"File not found: {img_path}")
        print("Please update 'img_path' at the bottom of the script to a real image.")
        return

    print(f"Sending {img_path} to API endpoint {API_URL}...")
    with open(img_path, "rb") as f:
        files = {"file": f}
        try:
            response = requests.post(API_URL, files=files)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"API Request failed: {e}")
            return

    data = response.json()
    predictions = data.get("predictions", {})
    
    if not predictions:
        print("No predictions returned from API.")
        return

    print("--- API Response ---")
    print(f"Species: {predictions.get('species')}")
    print(f"Confidence: {predictions.get('confidence')}")

    heatmap_base64 = predictions.get("heatmap_image")
    if not heatmap_base64:
        print("API did not return a heatmap_image.")
        return

    print("Heatmap received! Decoding and displaying...")
    
    # Extract base64 part, ignoring the "data:image/jpeg;base64," prefix
    encoded_data = heatmap_base64.split(",")[1] if "," in heatmap_base64 else heatmap_base64
    img_data = base64.b64decode(encoded_data)
    
    nparr = np.frombuffer(img_data, np.uint8)
    heatmap_img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    heatmap_img = cv2.cvtColor(heatmap_img, cv2.COLOR_BGR2RGB)

    original_img = cv2.imread(img_path)
    original_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB)

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.title("Original Uploaded Image")
    plt.imshow(original_img)
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title("API Response Heatmap")
    plt.imshow(heatmap_img)
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # ⚠️ Replace this with a real image path from your dataset
    img_path = "path/to/your/leaf_image.jpg"
    test_api_heatmap(img_path)
