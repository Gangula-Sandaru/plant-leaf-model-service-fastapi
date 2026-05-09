import json

notebook_path = "c:/Users/GANGULA/JupiterNoteBook/leaf-disease-ai-model/train_plant_disease.ipynb"

with open(notebook_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

# The last two cells were added by our previous script. Let's remove them.
# Assuming the last cell is the code cell and the second-to-last is the markdown cell we added.
if len(nb["cells"]) >= 2 and nb["cells"][-2]["source"] == ["## Grad-CAM Visualization\n", "Visualize the highly activated regions and draw circles around them."]:
    nb["cells"].pop()
    nb["cells"].pop()

gradcam_code = """import numpy as np
import tensorflow as tf
import cv2
import matplotlib.pyplot as plt

def get_last_conv_layer_name(model):
    for layer in reversed(model.layers):
        if isinstance(layer, tf.keras.layers.Conv2D):
            return layer.name
    raise ValueError("No Conv2D layer found in the model")

def make_gradcam_heatmap(img_array, model, last_conv_layer_name, pred_index=None):
    last_conv_layer = model.get_layer(last_conv_layer_name)
    last_conv_layer_model = tf.keras.Model(model.inputs, last_conv_layer.output)

    classifier_input = tf.keras.Input(shape=last_conv_layer.output.shape[1:])
    x = classifier_input
    
    layer_idx = model.layers.index(last_conv_layer)
    for layer in model.layers[layer_idx+1:]:
        x = layer(x)
    classifier_model = tf.keras.Model(classifier_input, x)

    with tf.GradientTape() as tape:
        last_conv_layer_output = last_conv_layer_model(img_array)
        tape.watch(last_conv_layer_output)
        preds = classifier_model(last_conv_layer_output)
        if pred_index is None:
            pred_index = tf.argmax(preds[0])
        class_channel = preds[:, pred_index]

    grads = tape.gradient(class_channel, last_conv_layer_output)
    if grads is None:
        raise ValueError("Gradient calculation failed.")
        
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    last_conv_layer_output = last_conv_layer_output[0]
    heatmap = last_conv_layer_output @ tf.expand_dims(pooled_grads, axis=-1)
    heatmap = tf.squeeze(heatmap)

    heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
    heatmap_numpy = heatmap.numpy()
    
    if np.isnan(heatmap_numpy).any():
        heatmap_numpy = np.nan_to_num(heatmap_numpy)
        
    return heatmap_numpy

def save_and_display_gradcam(img_path, heatmap, alpha=0.4):
    img = cv2.imread(img_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    heatmap = np.uint8(255 * heatmap)
    jet = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
    jet = cv2.cvtColor(jet, cv2.COLOR_BGR2RGB)
    jet = cv2.resize(jet, (img.shape[1], img.shape[0]))

    superimposed_img = cv2.addWeighted(jet, alpha, img, 1 - alpha, 0)

    _, thresh = cv2.threshold(heatmap, 150, 255, cv2.THRESH_BINARY)
    thresh = cv2.resize(thresh, (img.shape[1], img.shape[0]))
    
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    for contour in contours:
        if cv2.contourArea(contour) > 50:
            (x, y), radius = cv2.minEnclosingCircle(contour)
            center = (int(x), int(y))
            radius = int(radius)
            cv2.circle(superimposed_img, center, radius, (255, 0, 0), 2)

    plt.figure(figsize=(10, 10))
    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(img)
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title("Grad-CAM with Heatmap & Circles")
    plt.imshow(superimposed_img)
    plt.axis('off')
    
    plt.show()

# Example usage:
# img_path = "valid/Apple___Apple_scab/0a5e9323-dbad-432d-ac58-d291718345d9___FREC_Scab 3417_new30degFlipLR.JPG" # Update with actual image path
# img = tf.keras.preprocessing.image.load_img(img_path, target_size=(128, 128))
# img_array = tf.keras.preprocessing.image.img_to_array(img)
# img_array = np.expand_dims(img_array, axis=0)

# last_conv_layer = get_last_conv_layer_name(model)
# heatmap = make_gradcam_heatmap(img_array, model, last_conv_layer)
# save_and_display_gradcam(img_path, heatmap)
"""

new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [line + "\n" for line in gradcam_code.split("\n")]
}
new_cell["source"][-1] = new_cell["source"][-1].rstrip("\n")

nb["cells"].append({
    "cell_type": "markdown",
    "metadata": {},
    "source": ["## Grad-CAM Visualization\n", "Visualize the highly activated regions and draw circles around them."]
})
nb["cells"].append(new_cell)

with open(notebook_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1)
