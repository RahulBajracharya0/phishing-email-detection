import pandas as pd

from phishing.predictor import predict_email

df = pd.read_csv("data/check_set.csv")
rows = []
for text, label in zip(df.text, df.label):
    r = predict_email(text)
    rows.append((label, r["verdict"], r["phishing_probability"], text[:60]))

out = pd.DataFrame(rows, columns=["actual", "verdict", "phish_%", "email"])
pd.set_option("display.width", 200, "display.max_colwidth", 60)
print(out.to_string())

safe = out[out.actual == "Safe Email"]
ph = out[out.actual == "Phishing Email"]
print("\nSafe emails       -> safe: %d, suspicious: %d, phishing (false alarm): %d" % (
    (safe.verdict == "safe").sum(), (safe.verdict == "suspicious").sum(), (safe.verdict == "phishing").sum()))
print("Phishing emails   -> phishing: %d, suspicious: %d, safe (missed): %d" % (
    (ph.verdict == "phishing").sum(), (ph.verdict == "suspicious").sum(), (ph.verdict == "safe").sum()))
