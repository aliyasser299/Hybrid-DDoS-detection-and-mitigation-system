import joblib
import numpy as np
import os

MODEL_PATH = "ddos_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "ML model not found. Run train_ml.py first."
    )

model = joblib.load(MODEL_PATH)

def ml_detect(features):
    X = np.array(features).reshape(1, -1)
    prediction = model.predict(X)

    # -1 = anomaly, 1 = normal
    return prediction[0] == -1
