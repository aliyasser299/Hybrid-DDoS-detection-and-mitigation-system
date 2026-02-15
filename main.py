from features import extract_features
from threshold import threshold_detect
from ml_detector import ml_detect
from mitigation import mitigate

print("=" * 60)
print(" Hybrid DDoS Detection System (Threshold + ML)")
print("=" * 60)

while True:
    features, offenders = extract_features()

    print("\n[INFO] Features:", features)

    # FINAL DETECTION DECISION (THIS IS WHERE IT BELONGS)
    if threshold_detect(features):
        print("[WARNING] Threshold anomaly detected")

        if ml_detect(features):
            print("[ALERT] DDoS ATTACK CONFIRMED")
            mitigate(offenders)
        else:
            print("[INFO] ML validation passed (false positive avoided)")
    else:
        print("[OK] Traffic normal")
