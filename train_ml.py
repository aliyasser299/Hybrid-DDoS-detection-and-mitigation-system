import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

print("[+] Loading normal traffic features...")

# Each row = one time window of NORMAL traffic
X = np.loadtxt("normal_features.csv", delimiter=",")

print("[+] Training Isolation Forest model...")

model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

model.fit(X)

joblib.dump(model, "ddos_model.pkl")

print("[+] Model trained and saved as ddos_model.pkl")
