import pandas as pd
from phishing.predictor import load_model

model, info = load_model()
df = pd.read_csv("data/test.csv")
pos = info["positive_label"]

p = model.predict_proba(df.text)[:, list(model.classes_).index(pos)]
high, low = info["threshold"], info["review_threshold"]
is_phish = df.label == pos

zones = {
    "Phishing (>= %.3f)" % high: p >= high,
    "Suspicious (%.3f to %.3f)" % (low, high): (p >= low) & (p < high),
    "Safe (< %.3f)" % low: p < low,
}

print(f"{'Zone':32} {'Total':>6} {'Really phishing':>16} {'Really safe':>12}")
for name, mask in zones.items():
    print(f"{name:32} {mask.sum():>6} {(mask & is_phish).sum():>16} {(mask & ~is_phish).sum():>12}")