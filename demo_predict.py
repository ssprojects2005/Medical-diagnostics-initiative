import os
import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
import sys

# Constants
IMG_SIZE = 224
MODEL_PATH = 'brain_tumor_model.h5'
CLASS_NAMES = ['glioma', 'meningioma', 'notumor', 'pituitary']

def predict(image_path):
    if not os.path.exists(MODEL_PATH):
        print(f"Error: Model file {MODEL_PATH} not found. Please train the model first.")
        return

    # Load and preprocess image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image at {image_path}")
        return

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_resize = cv2.resize(img_rgb, (IMG_SIZE, IMG_SIZE))
    img_norm = img_resize / 255.0
    img_input = np.expand_dims(img_norm, axis=0)

    # Load model and predict
    print("Loading model and making prediction...")
    model = load_model(MODEL_PATH)
    prediction = model.predict(img_input)
    
    class_idx = np.argmax(prediction)
    confidence = prediction[0][class_idx] * 100
    
    print("-" * 30)
    print(f"File: {os.path.basename(image_path)}")
    print(f"Result: {CLASS_NAMES[class_idx].upper()}")
    print(f"Confidence: {confidence:.2f}%")
    print("-" * 30)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        predict(sys.argv[1])
    else:
        # Default test if no argument provided
        test_file = 'dataset/Testing/glioma/Te-gl_1.jpg'
        if os.path.exists(test_file):
            predict(test_file)
        else:
            print("Usage: python demo_predict.py <path_to_mri_image>")
