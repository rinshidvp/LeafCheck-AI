import os
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

CLASS_NAMES = ['Early Blight', 'Healthy', 'Late Blight']
CONFIDENCE_THRESHOLD = 0.75
IMG_SIZE = (224, 224)
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'weights', 'leafcheck_mobilenetv2.keras')

_model = None


def load_screening_model():
    global _model
    if _model is None:
        _model = tf.keras.models.load_model(MODEL_PATH)
    return _model


def preprocess_leaf_image(image_path):
    img = Image.open(image_path).convert('RGB')
    img = img.resize(IMG_SIZE, Image.Resampling.LANCZOS)
    arr = np.asarray(img, dtype=np.float32)
    arr = np.expand_dims(arr, axis=0)
    return preprocess_input(arr)


def screen_tomato_leaf(image_path):
    """
    Runs MobileNetV2 inference on a tomato leaf photograph.
    Returns the closest match if confidence >= 75%, otherwise flags as Uncertain
    so the grower can prioritize manual inspection or expert referral.
    """
    model = load_screening_model()
    batch = preprocess_leaf_image(image_path)
    probs = model.predict(batch, verbose=0)[0]

    best_idx = int(np.argmax(probs))
    best_prob = float(probs[best_idx])
    best_label = CLASS_NAMES[best_idx]
    confidence_pct = round(best_prob * 100.0, 1)

    if best_prob < CONFIDENCE_THRESHOLD:
        predicted_label = 'Uncertain'
        review_status = 'Expert Referral'
        recommendation = 'Pattern is ambiguous. Refer leaf sample for expert review.'
    elif best_label in ('Early Blight', 'Late Blight'):
        predicted_label = best_label
        review_status = 'Needs Inspection'
        recommendation = f'Visible {best_label.lower()} pattern detected. Prioritize plant inspection.'
    else:
        predicted_label = 'Healthy'
        review_status = 'Cleared'
        recommendation = 'No blight pattern detected. Continue routine monitoring.'

    return {
        'predicted_label': predicted_label,
        'closest_match': best_label,
        'confidence': confidence_pct,
        'review_status': review_status,
        'recommendation': recommendation,
    }
