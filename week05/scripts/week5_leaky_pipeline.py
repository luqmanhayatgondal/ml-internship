
"""Week 5 Thursday: corrected phishing URL evaluation.

Fixes:
1. Remove duplicate URLs before splitting.
2. Use stratified train/test splitting.
3. Fit StandardScaler only on training data using Pipeline.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score


# Locate the dataset relative to this Python script.
DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "week5_phishing_urls.csv"
)

df = pd.read_csv(DATA_PATH)

# Remove repeated URLs before splitting the dataset.
original_rows = len(df)
df = df.drop_duplicates(subset="url").copy()

print("Original rows:", original_rows)
print("Rows after removing duplicates:", len(df))
print("Duplicate URLs removed:", original_rows - len(df))


def features(u):
    return [
        len(u),
        sum(c.isdigit() for c in u),
        u.count("-"),
        u.count("."),
        int("@" in u),
        int(u.startswith("https")),
        len(re.findall(r"[?&=]", u)),
        int(bool(re.search(r"\d+\.\d+\.\d+\.\d+", u))),
    ]


X = np.array([features(u) for u in df["url"]])
y = df["label"].values

# Split first and preserve the class proportions.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=1,
    stratify=y,
)

# Scaling and model training happen together in a Pipeline.
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000)),
])

model.fit(X_train, y_train)

# Evaluate on data that was not used to fit the scaler or model.
y_pred = model.predict(X_test)

print("Corrected Accuracy:", round(accuracy_score(y_test, y_pred), 4))
