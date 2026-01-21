from __future__ import annotations

import numpy as np
from PIL import Image
import tensorflow as tf
from io import BytesIO
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "last_model.keras"

_model: tf.keras.Model | None = None

def load_model_once() -> tf.keras.Model:
    global _model
    if _model is None:
        _model = tf.keras.models.load_model(MODEL_PATH)
    return _model

def preprocess_image(image_bytes: bytes, target_size=(224, 224)) -> np.ndarray:
    """
    Devuelve un batch (1, H, W, C) normalizado [0,1].
    Ajusta target_size según tu modelo.
    """
    img = Image.open(BytesIO(image_bytes)).convert("RGB")
    img = img.resize(target_size)
    arr = np.array(img, dtype=np.float32) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr

def predict_smog(image_bytes: bytes) -> dict:
    model = load_model_once()
    x = preprocess_image(image_bytes)

    # salida típica binaria: [[p]] o [p]
    y = model.predict(x, verbose=0)

    p = float(np.ravel(y)[0])  # probabilidad de "smog" (asumido)
    label = "smog" if p >= 0.5 else "no_smog"
    confidence = p if label == "smog" else 1.0 - p

    return {"label": label, "confidence": round(confidence, 4), "p_smog": round(p, 4)}
