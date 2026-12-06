# Phishing Email Detector

A small web app that checks whether an email looks like a scam. Paste in the text and it gives one of three answers:

- **Safe**: it looks legitimate
- **Suspicious**: the model isn't sure, so check it yourself
- **Phishing**: it's likely a scam

It's a university project and a helper, not a guarantee. It can be wrong.

## Running it

These commands are for Windows PowerShell, from the project folder.

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. Press Ctrl + C to stop.

Tested with Python 3.14 on Windows. The saved model was trained with scikit-learn 1.9.1, so install the packages from `requirements.txt` rather than newer versions.

If the Model results page shows broken images, run `python generate_plots.py` to re-create the graphs.

## The data

- The original email dataset the project started with (already included in `data/emails.csv`)
- Extra emails from the CEAS 2008 and SpamAssassin files in the Kaggle "Phishing Email Dataset" by Naser Abdullah Alam
- Synthetic modern-style emails made from templates by `make_modern_emails.py`

## Retraining

The data is already in `data/emails.csv`, so you don't need to add it again.

```
python preprocess_data.py
python phishing_detector.py
```

## Testing

```
pytest
python check_modern.py
python analyze_review_zone.py
```

## Results

On the main test set (4,737 emails):

| Measure | Result |
|---|---|
| Safe emails wrongly marked Phishing | 0.5% |
| Phishing emails marked Safe | 1.5% |
| Phishing emails marked Phishing or Suspicious | 98.5% |
| Emails sent for manual review | 4.7% |

On 30 hand-written emails not used in training:

| Actual | Safe | Suspicious | Phishing |
|---|---|---|---|
| 15 safe emails | 12 | 3 | 0 |
| 15 phishing emails | 0 | 3 | 12 |

## Limitations

- Some genuine notifications, such as password resets, can be marked Suspicious.
- Much of the data is old (around 2008 or earlier).
- The modern training emails are synthetic.
- The 30 check emails are small in number and written in a similar style to the synthetic ones, so real-world results are probably worse.
- The main test set includes some synthetic emails, which may flatter the numbers.

## Main files

| File | What it does |
|---|---|
| `app.py` | Runs the web app |
| `preprocess_data.py` | Cleans and splits the data |
| `phishing_detector.py` | Trains and evaluates the models |
| `generate_plots.py` | Creates graphs |
| `add_data.py` | Adds emails to the dataset |
| `make_modern_emails.py` | Creates the synthetic emails |
| `check_modern.py` | Tests the model on the 30 check emails |
| `analyze_review_zone.py` | Reports the three-level results |



