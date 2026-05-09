import numpy as np
import tensorflow as tf
import cv2
import base64

def get_last_conv_layer_name(model):
    for layer in reversed(model.layers):
        # We need the last Conv2D layer
        if isinstance(layer, tf.keras.layers.Conv2D):
            return layer.name
    raise ValueError("No Conv2D layer found in the model")

def get_gradcam_heatmap(img_array, model, pred_index=None):
    last_conv_layer_name = get_last_conv_layer_name(model)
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
    
    # Check if grads is None
    if grads is None:
        raise ValueError("Gradient calculation failed. Ensure the model supports eager execution.")
        
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    last_conv_layer_output = last_conv_layer_output[0]
    heatmap = last_conv_layer_output @ tf.expand_dims(pooled_grads, axis=-1)
    heatmap = tf.squeeze(heatmap)

    heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
    heatmap_numpy = heatmap.numpy()
    
    if np.isnan(heatmap_numpy).any():
        heatmap_numpy = np.nan_to_num(heatmap_numpy)
        
    return heatmap_numpy

def create_gradcam_image_base64(img_bytes, heatmap, alpha=0.4):
    nparr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Rescale heatmap to 0-255
    heatmap_uint8 = np.uint8(255 * heatmap)
    
    # Use jet colormap to colorize heatmap
    jet = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)

    # Resize colormapped heatmap to match original image
    jet = cv2.resize(jet, (img.shape[1], img.shape[0]))

    # Superimpose the heatmap on original image
    superimposed_img = cv2.addWeighted(jet, alpha, img, 1 - alpha, 0)
    
    # Threshold heatmap to find highly activated regions
    _, thresh = cv2.threshold(heatmap_uint8, 150, 255, cv2.THRESH_BINARY)
    thresh = cv2.resize(thresh, (img.shape[1], img.shape[0]))
    
    # Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Circle the highly activated areas
    for contour in contours:
        if cv2.contourArea(contour) > 50: # filter out very small areas
            (x, y), radius = cv2.minEnclosingCircle(contour)
            center = (int(x), int(y))
            radius = int(radius)
            # Draw a red circle with thickness 2
            cv2.circle(superimposed_img, center, radius, (0, 0, 255), 2)
            
    # Encode to base64 to send via JSON
    _, buffer = cv2.imencode('.jpg', superimposed_img)
    base64_str = base64.b64encode(buffer).decode('utf-8')
    
    return f"data:image/jpeg;base64,{base64_str}"
