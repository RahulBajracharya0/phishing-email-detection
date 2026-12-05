import argparse
import email
import os
import re
import shutil
from email import policy

import pandas as pd

DATA = os.path.join("data", "emails.csv")
BACKUP = os.path.join("data", "emails_original.csv")
SAFE, PHISH = "Safe Email", "Phishing Email"


def strip_html(html):
    html = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", html)
    return re.sub(r"<[^>]+>", " ", html)


def read_message(path):
    """Return 'subject + body' text from an .eml or plain .txt file."""
    with open(path, "rb") as f:
        raw = f.read()
    try:
        msg = email.message_from_bytes(raw, policy=policy.default)
        subject = str(msg.get("subject", "") or "")
        body = msg.get_body(preferencelist=("plain", "html"))
        text = body.get_content() if body else ""
        if body is not None and body.get_content_type() == "text/html":
            text = strip_html(text)
        if not text.strip():
            text = raw.decode("utf-8", errors="ignore")
            subject = ""
    except Exception:
        text, subject = raw.decode("utf-8", errors="ignore"), ""
    return f"{subject} {text}".strip()


def from_folder(folder, label):
    rows = []
    for root, _, files in os.walk(folder):
        for name in files:
            if name.lower().endswith((".eml", ".txt", ".msg", "")) or "." not in name:
                text = read_message(os.path.join(root, name))
                if len(text) > 20:
                    rows.append({"Email Text": text[:20000], "Email Type": label})
    return pd.DataFrame(rows)


def from_mbox(path, label, limit):
    import mailbox
    rows = []
    for msg in mailbox.mbox(path):
        try:
            m = email.message_from_bytes(msg.as_bytes(), policy=policy.default)
            subject = str(m.get("subject", "") or "")
            body = m.get_body(preferencelist=("plain", "html"))
            text = body.get_content() if body else ""
            if body is not None and body.get_content_type() == "text/html":
                text = strip_html(text)
            text = f"{subject} {text}".strip()
        except Exception:
            continue
        if len(text) > 20:
            rows.append({"Email Text": text[:20000], "Email Type": label})
        if len(rows) >= limit:
            break
    return pd.DataFrame(rows)


def from_csv(path, text_col, label_col, only=None, limit=None):
    df = pd.read_csv(path)
    cols = [c.strip() for c in text_col.split(",")]  # e.g. "subject,body"
    text = df[cols].fillna("").astype(str).agg(" ".join, axis=1).str.strip()
    keep = text.str.len() > 20
    out = pd.DataFrame({"Email Text": text[keep].values})
    lab = df.loc[keep, label_col].astype(str).str.lower().values
    out["Email Type"] = [
        PHISH if any(k in v for k in ("phish", "spam", "1")) else SAFE for v in lab
    ]
    if only:
        want = SAFE if only == "safe" else PHISH
        out = out[out["Email Type"] == want]
    if limit and len(out) > limit:
        out = out.sample(n=limit, random_state=42)
    return out.reset_index(drop=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder")
    ap.add_argument("--label", choices=["safe", "phishing"])
    ap.add_argument("--mbox")
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--csv")
    ap.add_argument("--only", choices=["safe", "phishing"])
    ap.add_argument("--text-col")
    ap.add_argument("--label-col")
    a = ap.parse_args()

    if a.folder:
        if not a.label:
            ap.error("--label is required with --folder")
        new = from_folder(a.folder, SAFE if a.label == "safe" else PHISH)
    elif a.mbox:
        if not a.label:
            ap.error("--label is required with --mbox")
        new = from_mbox(a.mbox, SAFE if a.label == "safe" else PHISH, a.limit)
    elif a.csv:
        if not (a.text_col and a.label_col):
            ap.error("--text-col and --label-col are required with --csv")
        new = from_csv(a.csv, a.text_col, a.label_col, a.only, a.limit)
    else:
        ap.error("give --folder, --mbox or --csv")

    if new.empty:
        print("No emails found. Nothing added.")
        return

    if not os.path.exists(BACKUP):
        shutil.copy(DATA, BACKUP)
        print(f"Backup saved: {BACKUP}")

    old = pd.read_csv(DATA)
    keep = [c for c in old.columns if not c.startswith("Unnamed")]
    combined = pd.concat([old[keep], new], ignore_index=True)
    combined = combined.drop_duplicates(subset="Email Text")
    combined.to_csv(DATA, index=True, index_label="")
    print(f"Added {len(new)} emails.  Total now: {len(combined)}")
    print(combined["Email Type"].value_counts().to_string())


if __name__ == "__main__":
    main()