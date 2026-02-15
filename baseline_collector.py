import csv
from features import extract_features
import time

OUTPUT_FILE = "normal_features.csv"
SAMPLES = 50        # number of windows (50 × 10s = ~8 minutes)
DELAY = 1           # seconds between windows

print("[+] Collecting NORMAL traffic features...")
print("[+] Do NOT run attacks during this time")

with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)

    for i in range(SAMPLES):
        features, _ = extract_features()
        writer.writerow(features)
        print(f"[+] Collected sample {i+1}/{SAMPLES}: {features}")
        time.sleep(DELAY)

print(f"[✓] Done. Saved to {OUTPUT_FILE}")
